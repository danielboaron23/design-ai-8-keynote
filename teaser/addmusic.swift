import AVFoundation
// usage: swift addmusic.swift <video.mp4> <music file> <out.mp4> [gain 0..1] [fade-out seconds] [start in the music, seconds]
// Keeps the picture exactly as it is (no re-encode) and adds the music as AAC, cut to the film's length,
// with a short fade in and a longer fade out.
let a = CommandLine.arguments
guard a.count >= 4 else { print("usage: addmusic video music out [gain]"); exit(2) }
let gain = a.count > 4 ? Float(a[4]) ?? 0.9 : 0.9
let tail = a.count > 5 ? Double(a[5]) ?? 1.3 : 1.3          // seconds of fade-out at the end
let from = a.count > 6 ? Double(a[6]) ?? 0 : 0              // where in the music the film starts
let vAsset = AVURLAsset(url: URL(fileURLWithPath: a[1])), mAsset = AVURLAsset(url: URL(fileURLWithPath: a[2])), outURL = URL(fileURLWithPath: a[3])
guard let vTrack = vAsset.tracks(withMediaType: .video).first, let srcTrack = mAsset.tracks(withMediaType: .audio).first else { print("missing track"); exit(3) }
let dur = vAsset.duration, secs = CMTimeGetSeconds(dur)
// the stretch of music that is used, laid from zero so it lines up with the picture
let comp = AVMutableComposition(), mTrack = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
try! mTrack.insertTimeRange(CMTimeRange(start: CMTime(seconds: from, preferredTimescale: 600), duration: dur), of: srcTrack, at: .zero)
try? FileManager.default.removeItem(at: outURL)

let vReader = try! AVAssetReader(asset: vAsset)
let vOut = AVAssetReaderTrackOutput(track: vTrack, outputSettings: nil)            // compressed samples, untouched
vReader.add(vOut)

let mix = AVMutableAudioMix(), p = AVMutableAudioMixInputParameters(track: mTrack)
p.setVolumeRamp(fromStartVolume: 0, toEndVolume: gain, timeRange: CMTimeRange(start: .zero, duration: CMTime(seconds: 0.35, preferredTimescale: 600)))
p.setVolumeRamp(fromStartVolume: gain, toEndVolume: 0, timeRange: CMTimeRange(start: CMTime(seconds: secs - tail, preferredTimescale: 600), duration: CMTime(seconds: tail, preferredTimescale: 600)))
mix.inputParameters = [p]
let mReader = try! AVAssetReader(asset: comp)
mReader.timeRange = CMTimeRange(start: .zero, duration: dur)
let mOut = AVAssetReaderAudioMixOutput(audioTracks: [mTrack], audioSettings: [AVFormatIDKey: kAudioFormatLinearPCM, AVSampleRateKey: 44100, AVNumberOfChannelsKey: 2,
  AVLinearPCMBitDepthKey: 16, AVLinearPCMIsFloatKey: false, AVLinearPCMIsBigEndianKey: false, AVLinearPCMIsNonInterleaved: false])
mOut.audioMix = mix
mReader.add(mOut)

let writer = try! AVAssetWriter(outputURL: outURL, fileType: .mp4)
let vIn = AVAssetWriterInput(mediaType: .video, outputSettings: nil, sourceFormatHint: (vTrack.formatDescriptions.first as! CMFormatDescription))
let aIn = AVAssetWriterInput(mediaType: .audio, outputSettings: [AVFormatIDKey: kAudioFormatMPEG4AAC, AVSampleRateKey: 44100, AVNumberOfChannelsKey: 2, AVEncoderBitRateKey: 192000])
vIn.expectsMediaDataInRealTime = false; aIn.expectsMediaDataInRealTime = false
writer.add(vIn); writer.add(aIn); writer.shouldOptimizeForNetworkUse = true
vReader.startReading(); mReader.startReading(); writer.startWriting(); writer.startSession(atSourceTime: .zero)

let g = DispatchGroup()
g.enter(); vIn.requestMediaDataWhenReady(on: DispatchQueue(label: "v")) { while vIn.isReadyForMoreMediaData { if let s = vOut.copyNextSampleBuffer() { vIn.append(s) } else { vIn.markAsFinished(); g.leave(); return } } }
g.enter(); aIn.requestMediaDataWhenReady(on: DispatchQueue(label: "a")) { while aIn.isReadyForMoreMediaData { if let s = mOut.copyNextSampleBuffer() { aIn.append(s) } else { aIn.markAsFinished(); g.leave(); return } } }
g.wait()
let sem = DispatchSemaphore(value: 0); writer.finishWriting { sem.signal() }; sem.wait()
print(writer.status == .completed ? "ok \(outURL.lastPathComponent) · \(String(format: "%.1f", secs))s · music from \(String(format: "%.1f", from))s of \(String(format: "%.1f", CMTimeGetSeconds(mAsset.duration)))s" : "failed: \(String(describing: writer.error))")
