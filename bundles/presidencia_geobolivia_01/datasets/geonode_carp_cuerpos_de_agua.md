---
type: "Dataset"
title: "carp_cuerpos_de_agua"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/metadata.json"
    title: "Metadatos de geonode:carp_cuerpos_de_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "carp_cuerpos_de_agua"
    alt_label:
      - "geonode:carp_cuerpos_de_agua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 110938
      sha256: "526dd496a499185fef1b53368b958cafd11796ebc29e2829b23e2b863405f0e9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357834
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.855033, -19.500511, -57.224536, -17.902129]
---

# carp_cuerpos_de_agua

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:carp_cuerpos_de_agua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 133
- **Extensión WGS84:** `[-57.855033, -19.500511, -57.224536, -17.902129]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_cuerpos_de_agua`).
[^metadata]: Metadatos de geonode:carp_cuerpos_de_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_cuerpos_de_agua/datapackage.json`).
