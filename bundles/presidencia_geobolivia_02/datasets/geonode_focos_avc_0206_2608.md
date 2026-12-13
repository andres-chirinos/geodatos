---
type: "Dataset"
title: "focos_avc_0206_2608"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/metadata.json"
    title: "Metadatos de geonode:focos_avc_0206_2608 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "focos_avc_0206_2608"
    alt_label:
      - "geonode:focos_avc_0206_2608"
      - "geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15559
      sha256: "40af460f699268e09d24a7c935ceb39c581f9465cb4456a6c17f663b32002125"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69134
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.42555, -21.98691, -58.26737, -10.92642]
---

# focos_avc_0206_2608

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:focos_avc_0206_2608`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 164
- **Extensión WGS84:** `[-69.42555, -21.98691, -58.26737, -10.92642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_avc_0206_2608`).
[^metadata]: Metadatos de geonode:focos_avc_0206_2608 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_avc_0206_2608/datapackage.json`).
