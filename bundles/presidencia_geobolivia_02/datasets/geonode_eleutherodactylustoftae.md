---
type: "Dataset"
title: "eleutherodactylustoftae"
description: "Capa vectorial geonode:eleutherodactylustoftae de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/metadata.json"
    title: "Metadatos de geonode:eleutherodactylustoftae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eleutherodactylustoftae"
    alt_label:
      - "geonode:eleutherodactylustoftae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 163420
      sha256: "4df89324ad7d821a79119e0fe7453be6860ab439f61f43c800d5c8435b097018"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5113049
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 208270
      sha256: "dec2f144e0d5fde6d0e5f6f3d473c0e64848a7786b795b897619eca1fb385eab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.424995, -17.516664, -64.108327, -8.974997]
---

# eleutherodactylustoftae

Capa vectorial geonode:eleutherodactylustoftae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactylustoftae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6340
- **Extensión WGS84:** `[-75.424995, -17.516664, -64.108327, -8.974997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylustoftae`).
[^metadata]: Metadatos de geonode:eleutherodactylustoftae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylustoftae/datapackage.json`).
