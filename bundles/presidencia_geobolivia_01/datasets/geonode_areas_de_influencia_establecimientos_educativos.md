---
type: "Dataset"
title: "areas_de_influencia_establecimientos_educativos"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/metadata.json"
    title: "Metadatos de geonode:areas_de_influencia_establecimientos_educativos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areas_de_influencia_establecimientos_educativos"
    alt_label:
      - "geonode:areas_de_influencia_establecimientos_educativos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24932108
      sha256: "c584b7515fd6a02299c2815d2fc2fec286f2ed199106736495646874f2a9f619"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83960221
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.610507, -22.896882, -57.657781, -9.987698]
---

# areas_de_influencia_establecimientos_educativos

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:areas_de_influencia_establecimientos_educativos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17152
- **Extensión WGS84:** `[-69.610507, -22.896882, -57.657781, -9.987698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_establecimientos_educativos`).
[^metadata]: Metadatos de geonode:areas_de_influencia_establecimientos_educativos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_establecimientos_educativos/datapackage.json`).
