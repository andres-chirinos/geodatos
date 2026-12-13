---
type: "Dataset"
title: "key_biodiversity_areas"
description: "Capa vectorial mapbiomas-argentina:key_biodiversity_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/metadata.json"
    title: "Metadatos de mapbiomas-argentina:key_biodiversity_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "key_biodiversity_areas"
    alt_label:
      - "mapbiomas-argentina:key_biodiversity_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 271196
      sha256: "49c75599b815aa630443d562568d309263e3176fe08e763f6abc4a61a183bc96"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 945448
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100726
      sha256: "b8f032a0e11faf6e8fa2ac4b1d29e2d60bbdab18feba7a9f6a3d4baad120fa4d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5582, -54.9814, -53.657, -21.9145]
---

# key_biodiversity_areas

Capa vectorial mapbiomas-argentina:key_biodiversity_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:key_biodiversity_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 285
- **Extensión WGS84:** `[-73.5582, -54.9814, -53.657, -21.9145]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_key_biodiversity_areas`).
[^metadata]: Metadatos de mapbiomas-argentina:key_biodiversity_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_key_biodiversity_areas/datapackage.json`).
