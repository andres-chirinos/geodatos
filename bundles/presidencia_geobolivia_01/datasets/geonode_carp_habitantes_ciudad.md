---
type: "Dataset"
title: "carp_habitantes_ciudad"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/metadata.json"
    title: "Metadatos de geonode:carp_habitantes_ciudad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "carp_habitantes_ciudad"
    alt_label:
      - "geonode:carp_habitantes_ciudad"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11939
      sha256: "b9199d7e3f9c35f5d7424d5437c5cc1cbedca833eb8656ff254a4c59064bcfed"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43446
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.55507, -21.565661, -57.70963, -16.28362]
---

# carp_habitantes_ciudad

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:carp_habitantes_ciudad`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 143
- **Extensión WGS84:** `[-63.55507, -21.565661, -57.70963, -16.28362]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_habitantes_ciudad`).
[^metadata]: Metadatos de geonode:carp_habitantes_ciudad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_habitantes_ciudad/datapackage.json`).
