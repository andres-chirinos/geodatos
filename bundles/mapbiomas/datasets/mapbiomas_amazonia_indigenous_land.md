---
type: "Dataset"
title: "indigenous-land"
description: "Capa vectorial mapbiomas-amazonia:indigenous-land de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/metadata.json"
    title: "Metadatos de mapbiomas-amazonia:indigenous-land en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous-land"
    alt_label:
      - "mapbiomas-amazonia:indigenous-land"
      - "geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21422430
      sha256: "2e3473883819fee6488fea9838fc2610e09bb77edbb6d932fcf5b51d4e04da4b"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 118037322
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8025270
      sha256: "1e5d772f6c88c687935e35b6ee62b4e146d9951c35c5945d3a206dbd4b0c859b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.562, -20.522, -44.9114, 10.0592]
---

# indigenous-land

Capa vectorial mapbiomas-amazonia:indigenous-land de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-amazonia:indigenous-land`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7503
- **Extensión WGS84:** `[-79.562, -20.522, -44.9114, 10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_amazonia_indigenous_land`).
[^metadata]: Metadatos de mapbiomas-amazonia:indigenous-land en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_amazonia_indigenous_land/datapackage.json`).
