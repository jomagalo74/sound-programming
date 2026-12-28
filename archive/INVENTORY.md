# Patch inventory

Generated with [`tools/patch-inspector`](../tools/patch-inspector) (static analysis, no patch is executed):

```sh
python tools/patch-inspector/patch_inspector.py archive --root archive --strict
```

Columns: total objects, signal (`~`) objects, patch cords, subpatches, audio I/O objects found, and
automatic notes. "Unresolved" lists object names that are neither Pd vanilla objects nor local
abstractions: externals of the time (Gem, cyclone, OSC, comport), help-file abstractions, or
real portability bugs such as Max object names (`cycle`, `cycle~`) typed into Pd patches.

| Patch | Format | Objects | Signal | Conn. | Sub | Audio I/O | Notes |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `T1-2008-09/informatica-1/JMexperiments.pat` | pat-binary | 0 | 14 | 0 | 0 | ezdac~ | binary legacy Max format: counts are estimated from the symbol table; open and re-save in Max to convert to .maxpat |
| `T1-2008-09/informatica-1/exam-2009-07-13/gate-esame.maxpat` | maxpat | 28 | 12 | 29 | 0 | ezdac~ | — |
| `T1-2008-09/informatica-1/studio/2anno1.maxpat` | maxpat | 8 | 7 | 8 | 0 | ezdac~ | — |
| `T1-2008-09/informatica-1/studio/jm letovice.pat` | pat-binary | 0 | 0 | 0 | 0 | — | binary legacy Max format: counts are estimated from the symbol table; open and re-save in Max to convert to .maxpat |
| `T1-2008-09/informatica-1/studio/pianista aleatorio.maxpat` | maxpat | 41 | 1 | 49 | 0 | ezdac~ | — |
| `T2-2009-10/composizione-2/Bandpass.maxpat` | maxpat | 23 | 12 | 40 | 0 | ezdac~ | — |
| `T2-2009-10/elaborazione-numerica-1/scratch/SCRATCHPATCH2.pd` | pd | 22 | 7 | 29 | 1 | adc~, dac~ | unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/scratch/scratch/scratch.pd` | pd | 26 | 3 | 34 | 1 | dac~ | unresolved: gemhead, gemmouse, gemwin, graph, pix_image, pix_texture, rotateXYZ, square |
| `T2-2009-10/elaborazione-numerica-1/scratch/scratchytable.pd` | pd | 15 | 4 | 16 | 0 | — | hard-coded sample-rate literal(s): 44100; signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/elaborazione-numerica-1/studio/001-spettro.pd` | pd | 48 | 5 | 38 | 0 | dac~ | unresolved: adsr, armonica |
| `T2-2009-10/elaborazione-numerica-1/studio/001_garcia_scratch.pd` | pd | 11 | 6 | 11 | 1 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/studio/002_garcia_delayfiltri.pd` | pd | 36 | 21 | 38 | 1 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/studio/003_garcia_freeze1.pd` | pd | 35 | 26 | 45 | 2 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/studio/003_garcia_freeze2.pd` | pd | 82 | 34 | 108 | 2 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: adsr, graph |
| `T2-2009-10/elaborazione-numerica-1/studio/003_garcia_freeze3.pd` | pd | 68 | 34 | 71 | 2 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: adsr, graph |
| `T2-2009-10/elaborazione-numerica-1/studio/004_garcia_synht.pd` | pd | 98 | 34 | 131 | 2 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: adsr, graph |
| `T2-2009-10/elaborazione-numerica-1/studio/005_garcia_frenatasound.pd` | pd | 18 | 5 | 26 | 1 | dac~, writesf~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/studio/006_garcia_delay.pd` | pd | 13 | 9 | 14 | 0 | adc~, dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/007_garcia_burbujas.pd` | pd | 12 | 3 | 35 | 0 | dac~ | unresolved: cycle |
| `T2-2009-10/elaborazione-numerica-1/studio/008_garcia_alien.pd` | pd | 16 | 8 | 21 | 1 | adc~, dac~ | unresolved: graph, unsig~ |
| `T2-2009-10/elaborazione-numerica-1/studio/008_garcia_micaleatorio.pd` | pd | 43 | 19 | 52 | 3 | adc~, dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/Freeze sonoro.pd` | pd | 35 | 26 | 45 | 2 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/studio/Inizio 2.pd` | pd | 9 | 0 | 22 | 0 | — | — |
| `T2-2009-10/elaborazione-numerica-1/studio/Melodia aleatoria.pd` | pd | 12 | 3 | 15 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/Scala quarti tono.pd` | pd | 14 | 2 | 27 | 0 | dac~ | unresolved: dsp |
| `T2-2009-10/elaborazione-numerica-1/studio/accordi gliss.pd` | pd | 41 | 8 | 57 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/accordo variabile nel tempo.pd` | pd | 39 | 28 | 65 | 0 | dac~ | unresolved: unsig~ |
| `T2-2009-10/elaborazione-numerica-1/studio/cresc dim.pd` | pd | 21 | 8 | 29 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/delay.pd` | pd | 13 | 9 | 14 | 0 | adc~, dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/dll.pd` | pd | 22 | 13 | 25 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch); unresolved: pink~ |
| `T2-2009-10/elaborazione-numerica-1/studio/dos Melodias aleatorias.pd` | pd | 16 | 4 | 24 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/fischio gliss.pd` | pd | 10 | 3 | 11 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/freq + din.pd` | pd | 10 | 6 | 22 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/inizio pd.pd` | pd | 13 | 3 | 24 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/j.pd` | pd | 7 | 4 | 6 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/jm.pd` | pd | 1 | 0 | 1 | 0 | — | unresolved: oscil |
| `T2-2009-10/elaborazione-numerica-1/studio/lista freq e din.pd` | pd | 12 | 3 | 35 | 0 | dac~ | unresolved: cycle |
| `T2-2009-10/elaborazione-numerica-1/studio/melodia aleatoria k cambia cada 2 seg.pd` | pd | 25 | 6 | 42 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/metronomo a 2 tiempos.pd` | pd | 15 | 3 | 27 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/metronomo alleatorio.pd` | pd | 8 | 3 | 13 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/metronomo.pd` | pd | 9 | 3 | 14 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/mic osc.pd` | pd | 44 | 19 | 53 | 3 | adc~, dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/mic recorder.pd` | pd | 5 | 3 | 10 | 0 | adc~, dac~, writesf~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/osc consec.pd` | pd | 9 | 3 | 26 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/record.pd` | pd | 18 | 11 | 26 | 1 | adc~, dac~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/elaborazione-numerica-1/studio/scratch osc.pd` | pd | 16 | 8 | 21 | 1 | adc~, dac~ | unresolved: graph, unsig~ |
| `T2-2009-10/elaborazione-numerica-1/studio/sintesi aditiva.pd` | pd | 37 | 22 | 58 | 0 | adc~, dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/spiffero.pd` | pd | 10 | 3 | 16 | 0 | dac~ | — |
| `T2-2009-10/elaborazione-numerica-1/studio/volume mn.pd` | pd | 24 | 3 | 43 | 0 | dac~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Allpass.maxpat` | maxpat | 14 | 9 | 17 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Allpass2.maxpat` | maxpat | 14 | 9 | 17 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Biquad.maxpat` | maxpat | 35 | 23 | 47 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/FIR 4 poli Lowpass.maxpat` | maxpat | 54 | 38 | 73 | 0 | ezdac~, sfplay~ | hard-coded sample-rate literal(s): 44100 |
| `T2-2009-10/informatica-musicale-2/filters/Flanger.maxpat` | maxpat | 51 | 16 | 63 | 0 | dac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Highpass stereo.maxpat` | maxpat | 14 | 2 | 24 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Highpass.maxpat` | maxpat | 15 | 5 | 15 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/informatica-musicale-2/filters/IIR HP.maxpat` | maxpat | 14 | 9 | 18 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/IIR LP.maxpat` | maxpat | 14 | 9 | 18 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/IIR_COMB.maxpat` | maxpat | 21 | 9 | 25 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Lowpass stereo.maxpat` | maxpat | 14 | 2 | 24 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/filters/Lowpass.maxpat` | maxpat | 15 | 5 | 15 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/informatica-musicale-2/filters/onepole.maxpat` | maxpat | 5 | 3 | 6 | 0 | ezdac~, sfplay~ | — |
| `T2-2009-10/informatica-musicale-2/studio/100228 DF.maxpat` | maxpat | 5 | 5 | 7 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/FIR.maxpat` | maxpat | 25 | 19 | 32 | 0 | ezadc~, ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/FM.maxpat` | maxpat | 10 | 6 | 9 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/Frechen.maxpat` | maxpat | 12 | 9 | 13 | 0 | ezadc~, ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/IIR HP LP.maxpat` | maxpat | 9 | 8 | 9 | 0 | ezadc~, ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/IIR.maxpat` | maxpat | 22 | 11 | 23 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/IIR_low_high_pass.maxpat` | maxpat | 8 | 7 | 9 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/Manzanillo.maxpat` | maxpat | 9 | 6 | 9 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/Noise-modulated AM.maxpat` | maxpat | 13 | 8 | 15 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/Voice influence.maxpat` | maxpat | 16 | 10 | 21 | 0 | ezadc~, ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/effects.maxpat` | maxpat | 31 | 13 | 43 | 0 | ezdac~ | — |
| `T2-2009-10/informatica-musicale-2/studio/record.maxpat` | maxpat | 13 | 10 | 15 | 0 | ezadc~, ezdac~ | — |
| `T2-2009-10/linguaggi-di-programmazione/Live Performance.pd` | pd | 29 | 14 | 28 | 3 | adc~, dac~ | unresolved: graph, output~ |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/chelli.pd` | pd | 6 | 2 | 6 | 0 | dac~ | unresolved: cycle~ |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/Digibass.pd` | pd | 9 | 0 | 6 | 0 | — | — |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/ardu.pd` | pd | 36 | 2 | 51 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch); unresolved: autoscale, cycle~, sendOSC, stripnote |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/channel_1.pd` | pd | 70 | 13 | 105 | 1 | — | unresolved: graph |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/channel_2.pd` | pd | 70 | 13 | 105 | 1 | — | unresolved: graph |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/equalizer_1.pd` | pd | 30 | 14 | 52 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/equalizer_2.pd` | pd | 30 | 14 | 52 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/master.pd` | pd | 45 | 16 | 60 | 0 | dac~ | — |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/mutesolo_1.pd` | pd | 20 | 6 | 31 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/mutesolo_2.pd` | pd | 20 | 6 | 31 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/openloop.pd` | pd | 18 | 5 | 25 | 1 | writesf~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/panpot_1.pd` | pd | 24 | 10 | 26 | 1 | — | hard-coded sample-rate literal(s): 44100; unresolved: graph, tabread4 |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/panpot_2.pd` | pd | 24 | 10 | 26 | 1 | — | hard-coded sample-rate literal(s): 44100; unresolved: graph, tabread4 |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/syn-cz10.pd` | pd | 528 | 76 | 668 | 28 | — | unresolved: 808_state, b |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass/synth.pd` | pd | 100 | 34 | 130 | 2 | adc~ | hard-coded sample-rate literal(s): 44100; unresolved: adsr, graph, scale |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/digibass.maxpat` | maxpat | 23 | 1 | 20 | 0 | ezdac~ | — |
| `T2-2009-10/linguaggi-di-programmazione/accelerometer/prove Digital bass sensor.pd` | pd | 8 | 0 | 14 | 0 | — | unresolved: arduino, serial |
| `T3-2010-11/composizione-3/convolution.maxpat` | maxpat | 113 | 31 | 129 | 10 | — | — |
| `T3-2010-11/elaborazione-numerica-2/Mixer.pd` | pd | 17 | 10 | 18 | 0 | adc~, dac~ | — |
| `T3-2010-11/elaborazione-numerica-2/exam/01_Garcia_Spazializzazione 4 casse.pd` | pd | 55 | 34 | 65 | 2 | dac~, readsf~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T3-2010-11/elaborazione-numerica-2/exam/02-Garcia_Mixer.pd` | pd | 11 | 2 | 7 | 0 | adc~ | — |
| `T3-2010-11/elaborazione-numerica-2/exam/channel_1.pd` | pd | 70 | 13 | 105 | 1 | — | unresolved: graph |
| `T3-2010-11/elaborazione-numerica-2/exam/channel_2.pd` | pd | 70 | 13 | 105 | 1 | — | unresolved: graph |
| `T3-2010-11/elaborazione-numerica-2/exam/channel_3.pd` | pd | 70 | 13 | 105 | 1 | — | unresolved: graph |
| `T3-2010-11/elaborazione-numerica-2/exam/equalizer_1.pd` | pd | 30 | 14 | 52 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/elaborazione-numerica-2/exam/equalizer_2.pd` | pd | 30 | 14 | 52 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/elaborazione-numerica-2/exam/equalizer_3.pd` | pd | 30 | 14 | 52 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/elaborazione-numerica-2/exam/master.pd` | pd | 45 | 16 | 60 | 0 | dac~ | — |
| `T3-2010-11/elaborazione-numerica-2/exam/mutesolo_1.pd` | pd | 20 | 6 | 31 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/elaborazione-numerica-2/exam/mutesolo_2.pd` | pd | 20 | 6 | 31 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/elaborazione-numerica-2/exam/mutesolo_3.pd` | pd | 20 | 6 | 31 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/elaborazione-numerica-2/exam/openloop.pd` | pd | 18 | 5 | 25 | 1 | writesf~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T3-2010-11/elaborazione-numerica-2/exam/panpot_1.pd` | pd | 24 | 10 | 26 | 1 | — | hard-coded sample-rate literal(s): 44100; unresolved: graph, tabread4 |
| `T3-2010-11/elaborazione-numerica-2/exam/panpot_2.pd` | pd | 24 | 10 | 26 | 1 | — | hard-coded sample-rate literal(s): 44100; unresolved: graph, tabread4 |
| `T3-2010-11/elaborazione-numerica-2/exam/panpot_3.pd` | pd | 24 | 10 | 26 | 1 | — | hard-coded sample-rate literal(s): 44100; unresolved: graph, tabread4 |
| `T3-2010-11/elaborazione-numerica-2/exam/synth.pd` | pd | 98 | 34 | 130 | 2 | adc~ | hard-coded sample-rate literal(s): 44100; unresolved: adsr, graph |
| `T3-2010-11/elaborazione-numerica-2/studio/array.pd` | pd | 12 | 5 | 13 | 1 | adc~ | unresolved: cycle~, graph |
| `T3-2010-11/elaborazione-numerica-2/studio/rfft.pd` | pd | 10 | 9 | 18 | 0 | adc~, dac~ | — |
| `T3-2010-11/elaborazione-numerica-2/studio/seguidor de altura.pd` | pd | 6 | 5 | 8 | 0 | adc~, dac~ | — |
| `T3-2010-11/elaborazione-numerica-2/studio/spazializzazionejm.pd` | pd | 51 | 22 | 55 | 6 | dac~, readsf~ | hard-coded sample-rate literal(s): 44100; unresolved: graph |
| `T3-2010-11/informatica-3/studio/Channel Vocoder.maxpat` | maxpat | 53 | 36 | 95 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/Flanger.maxpat` | maxpat | 16 | 10 | 19 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/Harmonizer.maxpat` | maxpat | 35 | 21 | 44 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/Sah.maxpat` | maxpat | 19 | 6 | 15 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/Tabella sin.maxpat` | maxpat | 7 | 4 | 5 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/analisis_filter~.maxpat` | maxpat | 17 | 8 | 17 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/informatica-3/studio/efx_simul.maxpat` | maxpat | 51 | 18 | 54 | 1 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/fft_filter.maxpat` | maxpat | 12 | 7 | 17 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/informatica-3/studio/harm classe 2008.maxpat` | maxpat | 39 | 21 | 50 | 0 | ezdac~, sfplay~ | — |
| `T3-2010-11/informatica-3/studio/pfft_filter.maxpat` | maxpat | 16 | 5 | 19 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/pitch_transp_harmonizer.maxpat` | maxpat | 57 | 30 | 71 | 0 | ezdac~ | — |
| `T3-2010-11/informatica-3/studio/pvoc_inside.maxpat` | maxpat | 20 | 16 | 22 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/informatica-3/studio/pvoc_outside.maxpat` | maxpat | 22 | 8 | 34 | 0 | ezdac~, sfplay~ | — |
| `T3-2010-11/informatica-3/studio/pvocx.maxpat` | maxpat | 23 | 9 | 35 | 0 | ezdac~, sfplay~ | — |
| `T3-2010-11/informatica-3/studio/sintesis_filter~.maxpat` | maxpat | 8 | 2 | 7 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/informatica-3/studio/vocx.maxpat` | maxpat | 18 | 16 | 20 | 0 | — | signal objects without audio I/O (may be an abstraction or analysis-only patch) |
| `T3-2010-11/informatica-3/studio/windowing.maxpat` | maxpat | 21 | 12 | 22 | 0 | ezdac~ | — |
