---
type: "Dataset"
title: "Viviendas prestada por parientes o amigos (comunidades)"
description: "“El mapa representa la distribución territorial de las viviendas particulares ocupadas en calidad de préstamo por parientes o amigos. Su análisis permite identificar los patrones de tenencia de la vivienda y las diferencias entre las distintas unidades geográficas.” El Instituto Nacional de Estadís…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/metadata.json"
    title: "Metadatos de infospie:layer_viviendas_prestada_por_parientes_o_amigos_euxl2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas prestada por parientes o amigos (comunidades)"
    alt_label:
      - "infospie:layer_viviendas_prestada_por_parientes_o_amigos_euxl2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1230384
      sha256: "2d3eedf6b9838cf0ff6d35a21cef0aac467c083edb6fc5a640364c1c2165b06c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8247705
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 664131
      sha256: "697dc2a63f2c469fa34bcaf9042afad0df65f604112494d9d50577ebe15858a5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Viviendas prestada por parientes o amigos (comunidades)

“El mapa representa la distribución territorial de las viviendas particulares ocupadas en calidad de préstamo por parientes o amigos. Su análisis permite identificar los patrones de tenencia de la vivienda y las diferencias entre las distintas unidades geográficas.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_viviendas_prestada_por_parientes_o_amigos_euxl2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2)[^archive]
- **Fecha de archivado:** `2026-06-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2`).
[^metadata]: Metadatos de infospie:layer_viviendas_prestada_por_parientes_o_amigos_euxl2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_viviendas_prestada_por_parientes_o_amigos_euxl2/datapackage.json`).
