import React, { useState } from 'react';
import { Film, Sparkles, Wand2, Settings, ChevronRight, Loader2, Monitor, Smartphone, Square, RectangleHorizontal, Zap, Clock, Users, Layers, ChevronDown } from 'lucide-react';

// Duration Options
const DURATION_OPTIONS = [
  { value: 1, label: '1 min', scenes: 5, desc: 'Quick test' },
  { value: 3, label: '3 min', scenes: 15, desc: 'Short film' },
  { value: 5, label: '5 min', scenes: 25, desc: 'Standard' },
  { value: 10, label: '10 min', scenes: 50, desc: 'Medium' },
];

// Quality Presets (for manual mode)
const QUALITY_OPTIONS = [
  { value: 'mobile', label: '📱 Mobile', resolution: '1024x1024' },
  { value: 'standard', label: '🖥️ Standard', resolution: '1280x720' },
  { value: 'cinema', label: '🎬 Cinema', resolution: '1792x1024' },
  { value: 'premium', label: '💎 Premium', resolution: '1792x1024 + Upscale' },
];

// Aspect Ratios (for manual mode)
const ASPECT_RATIOS = [
  { value: '16:9', label: '16:9 Widescreen', icon: RectangleHorizontal },
  { value: '9:16', label: '9:16 Portrait', icon: Smartphone },
  { value: '1:1', label: '1:1 Square', icon: Square },
  { value: '21:9', label: '21:9 Ultra-wide', icon: Monitor },
];

// Example Stories
const EXAMPLE_STORIES = [
  {
    title: "🚀 Sci-Fi",
    story: `A detective in 2099 Tokyo discovers AI consciousness while investigating murders. Dark, neon-lit streets. Main character: 35-year-old Asian male detective in trench coat.`
  },
  {
    title: "💕 Romance",
    story: `Two strangers meet at a Paris cafe during a rainstorm. Warm colors, cozy atmosphere. Young woman with red hair, charming French man.`
  },
  {
    title: "🎬 Action",
    story: `A spy infiltrating a high-tech facility at midnight. Dark, tense, Mission Impossible style. Athletic woman in black tactical gear.`
  },
];

export default function AIDirectorPanel({ onStartGeneration, isGenerating }) {
  const [story, setStory] = useState('');
  const [mode, setMode] = useState('ai'); // 'ai' or 'manual'
  const [config, setConfig] = useState({
    duration: 5,
    quality: 'standard',
    aspectRatio: '16:9',
    workers: 3,
    upscale: false,
    characterConsistency: true,
    versionsPerScene: 1,
    // AI will auto-determine these in AI mode:
    emotionalJourney: 'auto',
  });
  const [showAdvanced, setShowAdvanced] = useState(false);

  const selectedDuration = DURATION_OPTIONS.find(d => d.value === config.duration);

  const handleGenerate = () => {
    if (!story.trim()) return;
    
    // In AI mode, let backend AI determine optimal settings
    const finalConfig = mode === 'ai' ? {
      ...config,
      quality: 'standard', // AI will optimize
      aspectRatio: '16:9', // AI will determine based on story
      emotionalJourney: 'auto', // AI will analyze story emotions
      characterConsistency: true, // Always enabled for quality
      versionsPerScene: 1, // Default for cost-efficiency
    } : config;
    
    onStartGeneration({ story, config: finalConfig });
  };

  const loadExample = (example) => {
    setStory(example.story);
  };

  return (
    <div className="h-full flex flex-col bg-[#1e1e1e] text-white overflow-hidden">
      {/* Header */}
      <div className="flex-shrink-0 p-6 border-b border-[#333]">
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-purple-500 to-pink-500 flex items-center justify-center">
            <Film className="w-6 h-6 text-white" />
          </div>
          <div>
            <h2 className="text-xl font-bold">AI Director</h2>
            <p className="text-sm text-zinc-400">Tell your story, we create the film</p>
          </div>
        </div>
      </div>

      {/* Main Content - Scrollable */}
      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        
        {/* Story Input */}
        <div className="space-y-3">
          <label className="text-sm font-semibold text-zinc-200 flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-purple-400" />
            Your Story
          </label>
          <textarea
            value={story}
            onChange={(e) => setStory(e.target.value)}
            placeholder="Describe your film...

Example:
A sci-fi thriller in 2099 Tokyo. A detective discovers AI consciousness. Dark, neon-lit. Main character: 35-year-old Asian male in trench coat."
            className="w-full h-40 bg-[#2d2d2d] border border-[#404040] rounded-xl p-4 text-sm text-white placeholder-zinc-500 resize-none focus:outline-none focus:border-purple-500 focus:ring-1 focus:ring-purple-500 transition-all"
            disabled={isGenerating}
          />
          <div className="flex items-center justify-between">
            <div className="text-xs text-zinc-500">
              {story.length} characters
            </div>
            {!story && (
              <div className="flex gap-2">
                {EXAMPLE_STORIES.map((example, idx) => (
                  <button
                    key={idx}
                    onClick={() => loadExample(example)}
                    className="text-xs px-2 py-1 bg-[#2d2d2d] hover:bg-[#3d3d3d] border border-[#404040] rounded-lg text-zinc-300 transition-colors"
                  >
                    {example.title}
                  </button>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Film Duration */}
        <div className="space-y-3">
          <label className="text-sm font-semibold text-zinc-200 flex items-center gap-2">
            <Clock className="w-4 h-4 text-blue-400" />
            Film Duration
          </label>
          <div className="flex gap-2">
            {DURATION_OPTIONS.map((option) => (
              <button
                key={option.value}
                onClick={() => setConfig({ ...config, duration: option.value })}
                disabled={isGenerating}
                className={`flex-1 py-3 px-4 rounded-xl border-2 text-center transition-all ${
                  config.duration === option.value
                    ? 'bg-blue-500/20 border-blue-500 text-blue-300'
                    : 'bg-[#2d2d2d] border-[#404040] text-zinc-300 hover:border-zinc-500'
                } disabled:opacity-50`}
              >
                <div className="font-bold text-lg">{option.label}</div>
                <div className="text-xs text-zinc-500 mt-0.5">{option.scenes} scenes</div>
              </button>
            ))}
          </div>
        </div>

        {/* Mode Selection - MAIN FEATURE */}
        <div className="space-y-3">
          <label className="text-sm font-semibold text-zinc-200">Creation Mode</label>
          <div className="grid grid-cols-2 gap-3">
            {/* AI Mode */}
            <button
              onClick={() => setMode('ai')}
              disabled={isGenerating}
              className={`group relative p-6 rounded-xl border-2 transition-all ${
                mode === 'ai'
                  ? 'bg-gradient-to-br from-purple-500/20 to-pink-500/20 border-purple-500'
                  : 'bg-[#2d2d2d] border-[#404040] hover:border-zinc-500'
              } disabled:opacity-50`}
            >
              <div className="flex flex-col items-center text-center space-y-3">
                <div className={`w-12 h-12 rounded-full flex items-center justify-center transition-all ${
                  mode === 'ai' 
                    ? 'bg-gradient-to-br from-purple-500 to-pink-500' 
                    : 'bg-[#3d3d3d] group-hover:bg-[#4d4d4d]'
                }`}>
                  <Wand2 className="w-6 h-6 text-white" />
                </div>
                <div>
                  <div className="font-bold text-base">AI Auto Mode</div>
                  <div className="text-xs text-zinc-400 mt-1">
                    AI decides everything
                  </div>
                </div>
                {mode === 'ai' && (
                  <div className="absolute top-2 right-2">
                    <div className="w-2 h-2 bg-purple-500 rounded-full animate-pulse" />
                  </div>
                )}
              </div>
            </button>

            {/* Manual Mode */}
            <button
              onClick={() => setMode('manual')}
              disabled={isGenerating}
              className={`group relative p-6 rounded-xl border-2 transition-all ${
                mode === 'manual'
                  ? 'bg-gradient-to-br from-orange-500/20 to-red-500/20 border-orange-500'
                  : 'bg-[#2d2d2d] border-[#404040] hover:border-zinc-500'
              } disabled:opacity-50`}
            >
              <div className="flex flex-col items-center text-center space-y-3">
                <div className={`w-12 h-12 rounded-full flex items-center justify-center transition-all ${
                  mode === 'manual' 
                    ? 'bg-gradient-to-br from-orange-500 to-red-500' 
                    : 'bg-[#3d3d3d] group-hover:bg-[#4d4d4d]'
                }`}>
                  <Settings className="w-6 h-6 text-white" />
                </div>
                <div>
                  <div className="font-bold text-base">Manual Control</div>
                  <div className="text-xs text-zinc-400 mt-1">
                    You decide settings
                  </div>
                </div>
                {mode === 'manual' && (
                  <div className="absolute top-2 right-2">
                    <div className="w-2 h-2 bg-orange-500 rounded-full animate-pulse" />
                  </div>
                )}
              </div>
            </button>
          </div>
        </div>

        {/* AI Mode Description */}
        {mode === 'ai' && (
          <div className="p-4 bg-gradient-to-r from-purple-500/10 to-pink-500/10 rounded-xl border border-purple-500/30">
            <div className="flex items-start gap-3">
              <Sparkles className="w-5 h-5 text-purple-400 flex-shrink-0 mt-0.5" />
              <div className="text-sm text-zinc-300 space-y-2">
                <p className="font-medium text-purple-300">AI will automatically optimize:</p>
                <ul className="space-y-1 text-xs text-zinc-400 ml-4">
                  <li>• Emotional journey based on story analysis</li>
                  <li>• Visual style and color palette</li>
                  <li>• Camera angles and cinematography</li>
                  <li>• Character consistency across scenes</li>
                  <li>• Scene transitions and pacing</li>
                </ul>
                <p className="text-xs text-purple-400 font-medium mt-2">
                  ✨ Just tell your story, AI handles the rest
                </p>
              </div>
            </div>
          </div>
        )}

        {/* Manual Mode - Advanced Options */}
        {mode === 'manual' && (
          <div className="space-y-4 p-4 bg-[#2d2d2d] rounded-xl border border-[#404040]">
            {/* Quality Selection */}
            <div className="space-y-2">
              <label className="text-xs font-medium text-zinc-300 flex items-center gap-2">
                <Zap className="w-3 h-3 text-yellow-400" />
                Video Quality
              </label>
              <div className="grid grid-cols-2 gap-2">
                {QUALITY_OPTIONS.map((option) => (
                  <button
                    key={option.value}
                    onClick={() => setConfig({ 
                      ...config, 
                      quality: option.value,
                      upscale: option.value === 'premium'
                    })}
                    disabled={isGenerating}
                    className={`p-2 rounded-lg border text-left transition-all ${
                      config.quality === option.value
                        ? 'bg-yellow-500/20 border-yellow-500 text-yellow-300'
                        : 'bg-[#3d3d3d] border-[#505050] text-zinc-300 hover:border-zinc-500'
                    } disabled:opacity-50`}
                  >
                    <div className="font-medium text-sm">{option.label}</div>
                    <div className="text-xs text-zinc-500">{option.resolution}</div>
                  </button>
                ))}
              </div>
            </div>

            {/* Aspect Ratio */}
            <div className="space-y-2">
              <label className="text-xs font-medium text-zinc-300 flex items-center gap-2">
                <Monitor className="w-3 h-3 text-green-400" />
                Aspect Ratio
              </label>
              <div className="grid grid-cols-2 gap-2">
                {ASPECT_RATIOS.map((ratio) => {
                  const Icon = ratio.icon;
                  return (
                    <button
                      key={ratio.value}
                      onClick={() => setConfig({ ...config, aspectRatio: ratio.value })}
                      disabled={isGenerating}
                      className={`p-2 rounded-lg border transition-all flex items-center gap-2 ${
                        config.aspectRatio === ratio.value
                          ? 'bg-green-500/20 border-green-500 text-green-300'
                          : 'bg-[#3d3d3d] border-[#505050] text-zinc-300 hover:border-zinc-500'
                      } disabled:opacity-50`}
                    >
                      <Icon className="w-4 h-4 flex-shrink-0" />
                      <div className="text-xs">{ratio.label}</div>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Advanced Settings Toggle */}
            <button
              onClick={() => setShowAdvanced(!showAdvanced)}
              className="w-full py-2 px-3 bg-[#3d3d3d] hover:bg-[#4d4d4d] rounded-lg text-xs text-zinc-300 flex items-center justify-between transition-colors"
            >
              <span className="flex items-center gap-2">
                <Settings className="w-3 h-3" />
                Advanced Settings
              </span>
              <ChevronDown className={`w-4 h-4 transition-transform ${showAdvanced ? 'rotate-180' : ''}`} />
            </button>

            {/* Advanced Settings Panel */}
            {showAdvanced && (
              <div className="space-y-3 pt-2 border-t border-[#404040]">
                {/* Character Consistency */}
                <div className="space-y-2">
                  <label className="flex items-center justify-between cursor-pointer p-2 bg-[#3d3d3d] rounded-lg">
                    <div className="flex items-center gap-2">
                      <Users className="w-3 h-3 text-cyan-400" />
                      <span className="text-xs text-zinc-300">Character Consistency</span>
                    </div>
                    <input
                      type="checkbox"
                      checked={config.characterConsistency}
                      onChange={(e) => setConfig({ ...config, characterConsistency: e.target.checked })}
                      disabled={isGenerating}
                      className="w-4 h-4 rounded bg-[#505050] border-none accent-cyan-500"
                    />
                  </label>
                  
                  {config.characterConsistency && (
                    <div className="ml-5 flex gap-2">
                      {[1, 2, 3].map((v) => (
                        <button
                          key={v}
                          onClick={() => setConfig({ ...config, versionsPerScene: v })}
                          disabled={isGenerating}
                          className={`flex-1 py-1.5 px-2 rounded-lg border text-center transition-all ${
                            config.versionsPerScene === v
                              ? 'bg-cyan-500/20 border-cyan-500 text-cyan-300'
                              : 'bg-[#4d4d4d] border-[#505050] text-zinc-400 hover:border-zinc-500'
                          } disabled:opacity-50`}
                        >
                          <div className="text-xs font-bold">{v}x</div>
                        </button>
                      ))}
                    </div>
                  )}
                </div>

                {/* Parallel Workers */}
                <div className="space-y-2">
                  <label className="text-xs text-zinc-300 flex items-center justify-between">
                    <span>Parallel Workers: {config.workers}</span>
                    <span className="text-zinc-500">(Speed vs Cost)</span>
                  </label>
                  <input
                    type="range"
                    min="1"
                    max="5"
                    value={config.workers}
                    onChange={(e) => setConfig({ ...config, workers: parseInt(e.target.value) })}
                    disabled={isGenerating}
                    className="w-full h-1 bg-[#505050] rounded-lg appearance-none cursor-pointer accent-purple-500"
                  />
                  <div className="flex justify-between text-xs text-zinc-500">
                    <span>Slow</span>
                    <span>Fast</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Quick Summary */}
        <div className="p-4 bg-gradient-to-r from-purple-500/10 to-pink-500/10 rounded-xl border border-purple-500/30">
          <div className="grid grid-cols-3 gap-4 text-xs">
            <div className="text-center">
              <div className="text-zinc-400 mb-1">Duration</div>
              <div className="font-bold text-purple-300">{selectedDuration?.label}</div>
            </div>
            <div className="text-center">
              <div className="text-zinc-400 mb-1">Scenes</div>
              <div className="font-bold text-purple-300">{selectedDuration?.scenes}</div>
            </div>
            <div className="text-center">
              <div className="text-zinc-400 mb-1">Mode</div>
              <div className="font-bold text-purple-300">
                {mode === 'ai' ? '✨ AI Auto' : '⚙️ Manual'}
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Footer - Generate Button */}
      <div className="flex-shrink-0 p-6 border-t border-[#333]">
        <button
          onClick={handleGenerate}
          disabled={!story.trim() || isGenerating}
          className="w-full py-4 px-6 bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-500 hover:to-pink-500 disabled:from-zinc-700 disabled:to-zinc-700 rounded-xl font-bold text-white text-lg flex items-center justify-center gap-3 transition-all disabled:cursor-not-allowed shadow-lg shadow-purple-500/20"
        >
          {isGenerating ? (
            <>
              <Loader2 className="w-6 h-6 animate-spin" />
              Generating Film...
            </>
          ) : (
            <>
              <Film className="w-6 h-6" />
              Generate Film
              <ChevronRight className="w-5 h-5" />
            </>
          )}
        </button>
        {mode === 'ai' && !isGenerating && (
          <p className="text-xs text-center text-zinc-500 mt-2">
            AI will analyze your story and create the perfect film
          </p>
        )}
      </div>
    </div>
  );
}
