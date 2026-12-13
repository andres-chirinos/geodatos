---
type: "Dataset"
title: "Poblacion con NBI pobres (comunidades)"
description: "“El mapa muestra la distribución espacial de la población clasificada como pobre según el método de Necesidades Básicas Insatisfechas (NBI). Permite identificar las áreas con mayores niveles de privación en las condiciones de vida y las diferencias territoriales existentes.” El Instituto Nacional d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_con_nbi_pobres_w4icgk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Poblacion con NBI pobres (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_con_nbi_pobres_w4icgk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1275311
      sha256: "e74de747ca980e4e5ddcd704f8a3f46d34de3223a0ab526864ced1ebf3a7d18f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7728818
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 905648
      sha256: "d7771f999afc889b52657230a898ab749f5c61d275cefef1440061cef06f710e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Poblacion con NBI pobres (comunidades)

“El mapa muestra la distribución espacial de la población clasificada como pobre según el método de Necesidades Básicas Insatisfechas (NBI). Permite identificar las áreas con mayores niveles de privación en las condiciones de vida y las diferencias territoriales existentes.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_con_nbi_pobres_w4icgk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk)[^archive]
- **Fecha de archivado:** `2026-06-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_con_nbi_pobres_w4icgk`).
[^metadata]: Metadatos de infospie:layer_poblacion_con_nbi_pobres_w4icgk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_con_nbi_pobres_w4icgk/datapackage.json`).
