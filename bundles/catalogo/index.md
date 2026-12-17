---
okf_version: "0.3"
title: "Catálogo Federado de Datos Geográficos de Bolivia (ODKN)"
description: "Hub federado ODKN v0.4 / OKF v0.3 que articula 52 geoservidores, 40 bundles hermanos y 9434 datasets vectoriales de Bolivia."
license: "CC0-1.0"
x-odkn:
  base_uri: "https://andres-chirinos.github.io/geodatos/odkn/catalogo/"
  tlp_ceiling: "TLP:CLEAR"
  prefixes:
    geodatos: "https://andres-chirinos.github.io/geodatos/odkn/"
    dct: "http://purl.org/dc/terms/"
    dcat: "http://www.w3.org/ns/dcat#"
    skos: "http://www.w3.org/2004/02/skos/core#"
    prov: "http://www.w3.org/ns/prov#"
    wikidata: "https://www.wikidata.org/entity/"
    epsg: "https://epsg.io/"
  type_map:
    Classification: "data"
    Crosswalk: "data"
---

# Catálogo Federado de Datos Geográficos de Bolivia (ODKN)

Bundle raíz del catálogo federado ODKN v0.4 / OKF v0.3 para `geodatos`. Agrupa los 4 planos de conocimiento y enlaza 40 bundles hermanos con 9,434 datasets vectoriales archivados.

## Planos del catálogo

- [Servicios OGC (52)](services/index.md)
- [Conceptos del dominio (6)](concepts/index.md)
- [Reglas de curación y operación (6)](rules/index.md)
- [Clasificaciones controladas (3)](classifications/index.md)
- [Datasets índice del repositorio (4)](datasets/index.md)
- [Variables Contract-First (4)](variables/index.md)
- [Computaciones DuckDB (2)](computations/index.md)

## Bundles hermanos registrados

- `abt_geo_01` (`abt.geo`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/abt_geo_01/`](https://andres-chirinos.github.io/geodatos/odkn/abt_geo_01/)
- `abt_geo_02` (`abt.geo`): 211 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/abt_geo_02/`](https://andres-chirinos.github.io/geodatos/odkn/abt_geo_02/)
- `aetn_mapas` (`aetn.mapas`): 5 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/aetn_mapas/`](https://andres-chirinos.github.io/geodatos/odkn/aetn_mapas/)
- `cobija_siscat` (`cobija.siscat`): 15 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/cobija_siscat/`](https://andres-chirinos.github.io/geodatos/odkn/cobija_siscat/)
- `colcapirhua_geoportal` (`colcapirhua.geoportal`): 28 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/colcapirhua_geoportal/`](https://andres-chirinos.github.io/geodatos/odkn/colcapirhua_geoportal/)
- `geobolivia_2021_01` (`geobolivia.2021`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/geobolivia_2021_01/`](https://andres-chirinos.github.io/geodatos/odkn/geobolivia_2021_01/)
- `geobolivia_2021_02` (`geobolivia.2021`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/geobolivia_2021_02/`](https://andres-chirinos.github.io/geodatos/odkn/geobolivia_2021_02/)
- `geobolivia_2021_03` (`geobolivia.2021`): 347 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/geobolivia_2021_03/`](https://andres-chirinos.github.io/geodatos/odkn/geobolivia_2021_03/)
- `ine_idg` (`ine.idg`): 330 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/ine_idg/`](https://andres-chirinos.github.io/geodatos/odkn/ine_idg/)
- `iniaf_geo` (`iniaf.geo`): 31 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/iniaf_geo/`](https://andres-chirinos.github.io/geodatos/odkn/iniaf_geo/)
- `inra_sinacar` (`inra.sinacar`): 27 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/inra_sinacar/`](https://andres-chirinos.github.io/geodatos/odkn/inra_sinacar/)
- `lapaz_sit` (`lapaz.sit`): 308 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/lapaz_sit/`](https://andres-chirinos.github.io/geodatos/odkn/lapaz_sit/)
- `lapaz_sit_alt` (`lapaz.sit_alt`): 413 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/lapaz_sit_alt/`](https://andres-chirinos.github.io/geodatos/odkn/lapaz_sit_alt/)
- `lapaz_ssem` (`lapaz.ssem`): 109 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/lapaz_ssem/`](https://andres-chirinos.github.io/geodatos/odkn/lapaz_ssem/)
- `mapbiomas` (`mapbiomas`): 223 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mapbiomas/`](https://andres-chirinos.github.io/geodatos/odkn/mapbiomas/)
- `mdpyep_sitap` (`mdpyep.sitap`): 275 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mdpyep_sitap/`](https://andres-chirinos.github.io/geodatos/odkn/mdpyep_sitap/)
- `mdryt_observatorioagro` (`mdryt.observatorioagro`): 164 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mdryt_observatorioagro/`](https://andres-chirinos.github.io/geodatos/odkn/mdryt_observatorioagro/)
- `mhe_geoportal` (`mhe.geoportal`): 296 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mhe_geoportal/`](https://andres-chirinos.github.io/geodatos/odkn/mhe_geoportal/)
- `minedu_seie` (`minedu.seie`): 6 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/minedu_seie/`](https://andres-chirinos.github.io/geodatos/odkn/minedu_seie/)
- `mingobierno_sigvds` (`mingobierno.sigvds`): 8 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mingobierno_sigvds/`](https://andres-chirinos.github.io/geodatos/odkn/mingobierno_sigvds/)
- `minplanifica_01` (`minplanifica`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/minplanifica_01/`](https://andres-chirinos.github.io/geodatos/odkn/minplanifica_01/)
- `minplanifica_02` (`minplanifica`): 130 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/minplanifica_02/`](https://andres-chirinos.github.io/geodatos/odkn/minplanifica_02/)
- `mmaya_oieau` (`mmaya.oieau`): 190 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mmaya_oieau/`](https://andres-chirinos.github.io/geodatos/odkn/mmaya_oieau/)
- `mmaya_siarh_2_01` (`mmaya.siarh_2`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mmaya_siarh_2_01/`](https://andres-chirinos.github.io/geodatos/odkn/mmaya_siarh_2_01/)
- `mmaya_siarh_2_02` (`mmaya.siarh_2`): 73 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mmaya_siarh_2_02/`](https://andres-chirinos.github.io/geodatos/odkn/mmaya_siarh_2_02/)
- `mmaya_smtcc` (`mmaya.smtcc`): 16 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/mmaya_smtcc/`](https://andres-chirinos.github.io/geodatos/odkn/mmaya_smtcc/)
- `planificacion_geobolivia_01` (`planificacion.geobolivia`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/planificacion_geobolivia_01/`](https://andres-chirinos.github.io/geodatos/odkn/planificacion_geobolivia_01/)
- `planificacion_geobolivia_02` (`planificacion.geobolivia`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/planificacion_geobolivia_02/`](https://andres-chirinos.github.io/geodatos/odkn/planificacion_geobolivia_02/)
- `planificacion_geobolivia_03` (`planificacion.geobolivia`): 368 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/planificacion_geobolivia_03/`](https://andres-chirinos.github.io/geodatos/odkn/planificacion_geobolivia_03/)
- `planificacion_geoinfo_01` (`planificacion.geoinfo`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/planificacion_geoinfo_01/`](https://andres-chirinos.github.io/geodatos/odkn/planificacion_geoinfo_01/)
- `planificacion_geoinfo_02` (`planificacion.geoinfo`): 159 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/planificacion_geoinfo_02/`](https://andres-chirinos.github.io/geodatos/odkn/planificacion_geoinfo_02/)
- `presidencia_geobolivia_01` (`presidencia.geobolivia`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_01/`](https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_01/)
- `presidencia_geobolivia_02` (`presidencia.geobolivia`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_02/`](https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_02/)
- `presidencia_geobolivia_03` (`presidencia.geobolivia`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_03/`](https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_03/)
- `presidencia_geobolivia_04` (`presidencia.geobolivia`): 450 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_04/`](https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_04/)
- `presidencia_geobolivia_05` (`presidencia.geobolivia`): 134 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_05/`](https://andres-chirinos.github.io/geodatos/odkn/presidencia_geobolivia_05/)
- `raisg_ama` (`raisg.ama`): 41 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/raisg_ama/`](https://andres-chirinos.github.io/geodatos/odkn/raisg_ama/)
- `sergeomin_idesig` (`sergeomin.idesig`): 41 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/sergeomin_idesig/`](https://andres-chirinos.github.io/geodatos/odkn/sergeomin_idesig/)
- `udape_sig` (`udape.sig`): 10 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/udape_sig/`](https://andres-chirinos.github.io/geodatos/odkn/udape_sig/)
- `umsa_iiag` (`umsa.iiag`): 76 datasets — [`https://andres-chirinos.github.io/geodatos/odkn/umsa_iiag/`](https://andres-chirinos.github.io/geodatos/odkn/umsa_iiag/)
