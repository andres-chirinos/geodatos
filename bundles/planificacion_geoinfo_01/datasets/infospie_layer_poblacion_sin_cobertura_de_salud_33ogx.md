---
type: "Dataset"
title: "Población sin cobertura de salud (comunidades)"
description: "“El mapa representa la distribución territorial de la población sin cobertura de salud. Su análisis permite identificar las zonas con menor acceso a servicios de aseguramiento en salud y las diferencias existentes entre las distintas unidades geográficas.” El Instituto Nacional de Estadísticas, Al…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_sin_cobertura_de_salud_33ogx en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población sin cobertura de salud (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_sin_cobertura_de_salud_33ogx"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1268163
      sha256: "64e16f54a446289276565ea060d9252bf38284274252f830ef4a42a3157fb28c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8088027
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 851665
      sha256: "5c9dd9027a12bf349f927c754e2c824f2d1c3e60a55cd0738c72b5a2e1f6e85e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población sin cobertura de salud (comunidades)

“El mapa representa la distribución territorial de la población sin cobertura de salud. Su análisis permite identificar las zonas con menor acceso a servicios de aseguramiento en salud y las diferencias existentes entre las distintas unidades geográficas.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_sin_cobertura_de_salud_33ogx`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx)[^archive]
- **Fecha de archivado:** `2026-06-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_cobertura_de_salud_33ogx`).
[^metadata]: Metadatos de infospie:layer_poblacion_sin_cobertura_de_salud_33ogx en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_cobertura_de_salud_33ogx/datapackage.json`).
