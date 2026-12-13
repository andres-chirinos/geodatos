---
type: "Dataset"
title: "wildlife_sanctuary"
description: "Capa vectorial mapbiomas-venezuela:wildlife_sanctuary de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:wildlife_sanctuary en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "wildlife_sanctuary"
    alt_label:
      - "mapbiomas-venezuela:wildlife_sanctuary"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2609
      sha256: "2b391153d9c59c9411057ec94bbe7dec3716cdb8af9fca8d9fb8f0b666603a08"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1722
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18812
      sha256: "d17561d2b5f3226d5cde81ae7592cebea84717b98425f45acdc7a7fa5c7ba5a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.2815, 11.8784, -69.9479, 11.9588]
---

# wildlife_sanctuary

Capa vectorial mapbiomas-venezuela:wildlife_sanctuary de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:wildlife_sanctuary`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-70.2815, 11.8784, -69.9479, 11.9588]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_sanctuary`).
[^metadata]: Metadatos de mapbiomas-venezuela:wildlife_sanctuary en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_sanctuary/datapackage.json`).
