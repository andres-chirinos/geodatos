---
type: "Dataset"
title: "Población con otra forma de eliminación basura (comunidades)"
description: "“El mapa representa la distribución territorial de la población cuyos hogares emplean otras formas de eliminación de residuos sólidos. Su análisis permite identificar la presencia de prácticas alternativas de disposición de basura y las brechas en la gestión integral de residuos.” El Instituto Naci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/metadata.json"
    title: "Metadatos de infospie:layer_otra_forma_de_eliminacion_basura_tbcpt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población con otra forma de eliminación basura (comunidades)"
    alt_label:
      - "infospie:layer_otra_forma_de_eliminacion_basura_tbcpt"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1221858
      sha256: "b7091f27f56e0147965714e3b56c77ecc7c9d8f9d01c98650a18a9f7c9e1d69b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7923891
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 643971
      sha256: "1bb9f7888c14ae00e25bb40cc1b30a29223f08b3594c397ab33fab46a8e9b620"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población con otra forma de eliminación basura (comunidades)

“El mapa representa la distribución territorial de la población cuyos hogares emplean otras formas de eliminación de residuos sólidos. Su análisis permite identificar la presencia de prácticas alternativas de disposición de basura y las brechas en la gestión integral de residuos.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_otra_forma_de_eliminacion_basura_tbcpt`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt)[^archive]
- **Fecha de archivado:** `2026-06-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_otra_forma_de_eliminacion_basura_tbcpt`).
[^metadata]: Metadatos de infospie:layer_otra_forma_de_eliminacion_basura_tbcpt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_otra_forma_de_eliminacion_basura_tbcpt/datapackage.json`).
