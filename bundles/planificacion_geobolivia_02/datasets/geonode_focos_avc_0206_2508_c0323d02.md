---
type: "Dataset"
title: "Focos avc 0206 2508"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/metadata.json"
    title: "Metadatos de geonode:focos_avc_0206_2508_c0323d02 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos avc 0206 2508"
    alt_label:
      - "geonode:focos_avc_0206_2508_c0323d02"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15636
      sha256: "a1253397f027e7b9603e182818f71d2e900b83a2c7a3c83ebdf450c289ad3f8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69772
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37009
      sha256: "24a12b9d43e92994d036660384304aa593467186bdd00d5442c274bce502bd5a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.42555, -21.98691, -58.26737, -10.92642]
---

# Focos avc 0206 2508

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_avc_0206_2508_c0323d02`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 160
- **Extensión WGS84:** `[-69.42555, -21.98691, -58.26737, -10.92642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2508_c0323d02`).
[^metadata]: Metadatos de geonode:focos_avc_0206_2508_c0323d02 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2508_c0323d02/datapackage.json`).
