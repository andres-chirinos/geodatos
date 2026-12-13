---
type: "Dataset"
title: "regional_conservation_areas"
description: "Capa vectorial mapbiomas-peru:regional_conservation_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/metadata.json"
    title: "Metadatos de mapbiomas-peru:regional_conservation_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "regional_conservation_areas"
    alt_label:
      - "mapbiomas-peru:regional_conservation_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 303409
      sha256: "30c7c0d6592a4a6ba1a2c91c09413b6ed45a82f49346ab9cc15328b7497fdb09"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1098643
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75588
      sha256: "c02f934a90cc8e8f00bf40a48c760d57b035efed4fe2a2a98b63e5945c7e5d82"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.4058, -17.5823, -69.6728, -2.3568]
---

# regional_conservation_areas

Capa vectorial mapbiomas-peru:regional_conservation_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:regional_conservation_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-80.4058, -17.5823, -69.6728, -2.3568]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_regional_conservation_areas`).
[^metadata]: Metadatos de mapbiomas-peru:regional_conservation_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_regional_conservation_areas/datapackage.json`).
