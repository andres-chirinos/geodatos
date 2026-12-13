---
type: "Dataset"
title: "natural_protected_areas"
description: "Capa vectorial mapbiomas-chaco:natural_protected_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/metadata.json"
    title: "Metadatos de mapbiomas-chaco:natural_protected_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "natural_protected_areas"
    alt_label:
      - "mapbiomas-chaco:natural_protected_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 273584
      sha256: "ef0e092293121053cbe4521228fd0f95a6f2b13dc3af9b7db3bb3692b20ae166"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1096302
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 95898
      sha256: "3c981368d97758d4e60561ded644609ec25cd96561f674837d306766e3d262b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2231, -33.5955, -56.1749, -17.5607]
---

# natural_protected_areas

Capa vectorial mapbiomas-chaco:natural_protected_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-chaco:natural_protected_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 133
- **Extensión WGS84:** `[-67.2231, -33.5955, -56.1749, -17.5607]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_natural_protected_areas`).
[^metadata]: Metadatos de mapbiomas-chaco:natural_protected_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_natural_protected_areas/datapackage.json`).
