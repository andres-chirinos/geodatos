# Catálogo Federado ODKN v0.4 / OKF v0.3 (`bundles/`)

Este directorio contiene el catálogo federado de `geodatos` en formato [ODKN v0.4 / OKF v0.3](https://github.com/andres-chirinos/odkn), organizado como un hub central (`bundles/catalogo/`) y bundles hermanos por proveedor (fragmentados en bloques de hasta 450 datasets para mantenerse muy por debajo del límite de 2.000 archivos y 50 MiB por bundle de `odkn`).

## Resumen actual

- **Bundles totales:** 41 (1 hub + 40 bundles hermanos)
- **Datasets en bundles hermanos:** 9,435
- **Registro máquina:** [`bundles.json`](bundles.json)

## Comandos

```bash
# Reconstruir todo el catálogo federado (solo stdlib Python 3.12)
python3 -m archivar.catalogo_odkn build

# Reconstruir una fuente puntual + refrescar el hub
python3 -m archivar.catalogo_odkn build --fuente lapaz_sit

# Validar todos los bundles con `odkn validate --strict --json`
python3 -m archivar.catalogo_odkn validate

# Empaquetar bundles como .tar.gz portables + SHA256SUMS
python3 -m archivar.catalogo_odkn pack --out dist/odkn
```

## Bundles

| Bundle | Tipo | Geoservidor | Parte | Datasets | Archivos |
| --- | --- | --- | --- | ---: | ---: |
| [`catalogo`](catalogo/index.md) | hub | — | 1/1 | 4 | 196 |
| [`abt_geo_01`](abt_geo_01/index.md) | provider | `abt.geo` | 1/2 | 450 | 1358 |
| [`abt_geo_02`](abt_geo_02/index.md) | provider | `abt.geo` | 2/2 | 212 | 644 |
| [`aetn_mapas`](aetn_mapas/index.md) | provider | `aetn.mapas` | 1/1 | 5 | 22 |
| [`cobija_siscat`](cobija_siscat/index.md) | provider | `cobija.siscat` | 1/1 | 15 | 53 |
| [`colcapirhua_geoportal`](colcapirhua_geoportal/index.md) | provider | `colcapirhua.geoportal` | 1/1 | 28 | 92 |
| [`geobolivia_2021_01`](geobolivia_2021_01/index.md) | historical | `geobolivia.2021` | 1/3 | 450 | 1357 |
| [`geobolivia_2021_02`](geobolivia_2021_02/index.md) | historical | `geobolivia.2021` | 2/3 | 450 | 1357 |
| [`geobolivia_2021_03`](geobolivia_2021_03/index.md) | historical | `geobolivia.2021` | 3/3 | 347 | 1048 |
| [`ine_idg`](ine_idg/index.md) | provider | `ine.idg` | 1/1 | 330 | 998 |
| [`iniaf_geo`](iniaf_geo/index.md) | provider | `iniaf.geo` | 1/1 | 31 | 100 |
| [`inra_sinacar`](inra_sinacar/index.md) | provider | `inra.sinacar` | 1/1 | 27 | 89 |
| [`lapaz_sit`](lapaz_sit/index.md) | provider | `lapaz.sit` | 1/1 | 308 | 931 |
| [`lapaz_sit_alt`](lapaz_sit_alt/index.md) | provider | `lapaz.sit_alt` | 1/1 | 413 | 1246 |
| [`lapaz_ssem`](lapaz_ssem/index.md) | provider | `lapaz.ssem` | 1/1 | 109 | 335 |
| [`mapbiomas`](mapbiomas/index.md) | provider | `mapbiomas` | 1/1 | 223 | 676 |
| [`mdpyep_sitap`](mdpyep_sitap/index.md) | provider | `mdpyep.sitap` | 1/1 | 275 | 833 |
| [`mdryt_observatorioagro`](mdryt_observatorioagro/index.md) | provider | `mdryt.observatorioagro` | 1/1 | 164 | 499 |
| [`mhe_geoportal`](mhe_geoportal/index.md) | provider | `mhe.geoportal` | 1/1 | 296 | 896 |
| [`minedu_seie`](minedu_seie/index.md) | provider | `minedu.seie` | 1/1 | 6 | 25 |
| [`mingobierno_sigvds`](mingobierno_sigvds/index.md) | provider | `mingobierno.sigvds` | 1/1 | 8 | 32 |
| [`minplanifica_01`](minplanifica_01/index.md) | provider | `minplanifica` | 1/2 | 450 | 1357 |
| [`minplanifica_02`](minplanifica_02/index.md) | provider | `minplanifica` | 2/2 | 130 | 397 |
| [`mmaya_oieau`](mmaya_oieau/index.md) | provider | `mmaya.oieau` | 1/1 | 190 | 578 |
| [`mmaya_siarh_2_01`](mmaya_siarh_2_01/index.md) | provider | `mmaya.siarh_2` | 1/2 | 450 | 1357 |
| [`mmaya_siarh_2_02`](mmaya_siarh_2_02/index.md) | provider | `mmaya.siarh_2` | 2/2 | 73 | 226 |
| [`mmaya_smtcc`](mmaya_smtcc/index.md) | provider | `mmaya.smtcc` | 1/1 | 16 | 56 |
| [`planificacion_geobolivia_01`](planificacion_geobolivia_01/index.md) | provider | `planificacion.geobolivia` | 1/3 | 450 | 1357 |
| [`planificacion_geobolivia_02`](planificacion_geobolivia_02/index.md) | provider | `planificacion.geobolivia` | 2/3 | 450 | 1357 |
| [`planificacion_geobolivia_03`](planificacion_geobolivia_03/index.md) | provider | `planificacion.geobolivia` | 3/3 | 368 | 1111 |
| [`planificacion_geoinfo_01`](planificacion_geoinfo_01/index.md) | provider | `planificacion.geoinfo` | 1/2 | 450 | 1357 |
| [`planificacion_geoinfo_02`](planificacion_geoinfo_02/index.md) | provider | `planificacion.geoinfo` | 2/2 | 159 | 484 |
| [`presidencia_geobolivia_01`](presidencia_geobolivia_01/index.md) | provider | `presidencia.geobolivia` | 1/5 | 450 | 1357 |
| [`presidencia_geobolivia_02`](presidencia_geobolivia_02/index.md) | provider | `presidencia.geobolivia` | 2/5 | 450 | 1357 |
| [`presidencia_geobolivia_03`](presidencia_geobolivia_03/index.md) | provider | `presidencia.geobolivia` | 3/5 | 450 | 1357 |
| [`presidencia_geobolivia_04`](presidencia_geobolivia_04/index.md) | provider | `presidencia.geobolivia` | 4/5 | 450 | 1357 |
| [`presidencia_geobolivia_05`](presidencia_geobolivia_05/index.md) | provider | `presidencia.geobolivia` | 5/5 | 134 | 409 |
| [`raisg_ama`](raisg_ama/index.md) | provider | `raisg.ama` | 1/1 | 41 | 131 |
| [`sergeomin_idesig`](sergeomin_idesig/index.md) | provider | `sergeomin.idesig` | 1/1 | 41 | 131 |
| [`udape_sig`](udape_sig/index.md) | provider | `udape.sig` | 1/1 | 10 | 38 |
| [`umsa_iiag`](umsa_iiag/index.md) | provider | `umsa.iiag` | 1/1 | 76 | 235 |
