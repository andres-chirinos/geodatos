---
type: "Dataset"
title: "protected_natural_area"
description: "Capa vectorial mapbiomas-ecuador:protected_natural_area de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:protected_natural_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "protected_natural_area"
    alt_label:
      - "mapbiomas-ecuador:protected_natural_area"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1339049
      sha256: "2f71712fca0ecd4683548a0e43b3fe2bd9cd1113b597debc3527e1e1c943aee2"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7772837
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 269683
      sha256: "c3a9470f0a37e957026e7dcb558092c7dd2b4933191f3e28970f45cdbb067e77"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-92.0092, -4.7968, -75.2213, 1.6816]
---

# protected_natural_area

Capa vectorial mapbiomas-ecuador:protected_natural_area de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:protected_natural_area`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-92.0092, -4.7968, -75.2213, 1.6816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_protected_natural_area`).
[^metadata]: Metadatos de mapbiomas-ecuador:protected_natural_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_protected_natural_area/datapackage.json`).
