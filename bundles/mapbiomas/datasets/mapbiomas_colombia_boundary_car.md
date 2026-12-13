---
type: "Dataset"
title: "boundary_car"
description: "Capa vectorial mapbiomas-colombia:boundary_car de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/metadata.json"
    title: "Metadatos de mapbiomas-colombia:boundary_car en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "boundary_car"
    alt_label:
      - "mapbiomas-colombia:boundary_car"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3409715
      sha256: "42e8617f015f94b915c800b16bcd986806766a614b7a87f60860f87db8656d59"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17474687
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 809684
      sha256: "3e4bc9c01d1eabc666bb1c14483d9c6c66a96f9986c103d73af5374c1d19c3bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.7356, -4.2329, -66.8472, 13.3947]
---

# boundary_car

Capa vectorial mapbiomas-colombia:boundary_car de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:boundary_car`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-81.7356, -4.2329, -66.8472, 13.3947]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_boundary_car`).
[^metadata]: Metadatos de mapbiomas-colombia:boundary_car en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_boundary_car/datapackage.json`).
