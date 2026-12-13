---
type: "Dataset"
title: "Recurrencia Municipal de Granizadas 2002-2023"
description: "La presente información muestra la recurrencia de granizadas en todo el Estado, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_municipal_de_granizadas_20022023_izgh2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia Municipal de Granizadas 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_municipal_de_granizadas_20022023_izgh2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3759534
      sha256: "938de35d12a9e7ef379358661353968685cc9dfe552a6fc00bf41471ae5cf4ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11231495
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 602082
      sha256: "e040f398353a14ecaff49e53cf8d72915d6b509acac3a0d779a991d2e2221b93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468941, -22.898048, -62.763783, -11.087287]
---

# Recurrencia Municipal de Granizadas 2002-2023

La presente información muestra la recurrencia de granizadas en todo el Estado, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_municipal_de_granizadas_20022023_izgh2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 211
- **Extensión WGS84:** `[-69.468941, -22.898048, -62.763783, -11.087287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_granizada_3dc9c9444c94`).
[^metadata]: Metadatos de infospie:layer_recurrencia_municipal_de_granizadas_20022023_izgh2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_granizadas_20022023_izgh2/datapackage.json`).
