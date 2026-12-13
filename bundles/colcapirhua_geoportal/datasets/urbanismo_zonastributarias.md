---
type: "Dataset"
title: "zonasTributarias"
description: "Layer-Group type layer: Urbanismo:zonasTributarias"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/metadata.json"
    title: "Metadatos de Urbanismo:zonasTributarias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonasTributarias"
    alt_label:
      - "Urbanismo:zonasTributarias"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1025618
      sha256: "25aade69a5f23bd36cb8f0fe741ee07d62ccb2377f01f75c1dd4b003d633a8af"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2453113
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256069, -17.424439, -66.207353, -17.350056]
---

# zonasTributarias

Layer-Group type layer: Urbanismo:zonasTributarias

## Ficha técnica

- **Capa original:** `Urbanismo:zonasTributarias`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1881
- **Extensión WGS84:** `[-66.256069, -17.424439, -66.207353, -17.350056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_zonastributarias`).
[^metadata]: Metadatos de Urbanismo:zonasTributarias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_zonastributarias/datapackage.json`).
