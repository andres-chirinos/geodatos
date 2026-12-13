---
type: "Dataset"
title: "vegetation_unit"
description: "Capa vectorial mapbiomas-argentina:vegetation_unit de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/metadata.json"
    title: "Metadatos de mapbiomas-argentina:vegetation_unit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vegetation_unit"
    alt_label:
      - "mapbiomas-argentina:vegetation_unit"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 648746
      sha256: "8ead3a83c2f51559f335fa98c83ad6f881ae6da8be23887b01236f22d503fce4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2293942
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 266182
      sha256: "17827a9d8d2206c219718ae8a33345e730be5fe1b5a981283697f9e050b34887"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5741, -55.0579, -53.6356, -21.7776]
---

# vegetation_unit

Capa vectorial mapbiomas-argentina:vegetation_unit de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:vegetation_unit`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-73.5741, -55.0579, -53.6356, -21.7776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_vegetation_unit`).
[^metadata]: Metadatos de mapbiomas-argentina:vegetation_unit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_vegetation_unit/datapackage.json`).
