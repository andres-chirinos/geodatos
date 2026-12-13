---
type: "Dataset"
title: "priority_bio_conservation_areas"
description: "Capa vectorial mapbiomas-layers:priority_bio_conservation_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/metadata.json"
    title: "Metadatos de mapbiomas-layers:priority_bio_conservation_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "priority_bio_conservation_areas"
    alt_label:
      - "mapbiomas-layers:priority_bio_conservation_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16579203
      sha256: "66a0e2b920fabc1120cdff38a0557745663413ca0f1b7101ff8ab098280e1b73"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98772007
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5659039
      sha256: "e0b1ebcbade9da6565ba7ddb0a598ec8f73a8a70c04dbbe18c767993087fbd31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5098, -33.7473, -34.7914, 4.2693]
---

# priority_bio_conservation_areas

Capa vectorial mapbiomas-layers:priority_bio_conservation_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:priority_bio_conservation_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1967
- **Extensión WGS84:** `[-73.5098, -33.7473, -34.7914, 4.2693]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_priority_bio_conservation_areas`).
[^metadata]: Metadatos de mapbiomas-layers:priority_bio_conservation_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_priority_bio_conservation_areas/datapackage.json`).
