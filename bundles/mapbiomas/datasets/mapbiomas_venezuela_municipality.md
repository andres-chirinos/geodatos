---
type: "Dataset"
title: "municipality"
description: "Capa vectorial mapbiomas-venezuela:municipality de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:municipality en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipality"
    alt_label:
      - "mapbiomas-venezuela:municipality"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4296275
      sha256: "902051485a0388b2f76fd674c32aa14aecdd90d82dcf66e982ef87e046042153"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22050857
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1806439
      sha256: "4ac887a5be83b4052e5c9e984e483da26b65e5f3b77844a870530d977d7fa119"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.3668, 0.6469, -59.7404, 12.1969]
---

# municipality

Capa vectorial mapbiomas-venezuela:municipality de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:municipality`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 335
- **Extensión WGS84:** `[-73.3668, 0.6469, -59.7404, 12.1969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_municipality`).
[^metadata]: Metadatos de mapbiomas-venezuela:municipality en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_municipality/datapackage.json`).
