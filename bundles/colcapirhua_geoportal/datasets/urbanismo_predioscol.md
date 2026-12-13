---
type: "Dataset"
title: "prediosCol"
description: "Layer-Group type layer: Urbanismo:prediosCol"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/metadata.json"
    title: "Metadatos de Urbanismo:prediosCol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "prediosCol"
    alt_label:
      - "Urbanismo:prediosCol"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2512155
      sha256: "c6b8db20125f2a0100e4783ff6490efb40e4be672bb1f37fe945b49b0b386174"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19237080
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256069, -17.422675, -66.207418, -17.350149]
---

# prediosCol

Layer-Group type layer: Urbanismo:prediosCol

## Ficha técnica

- **Capa original:** `Urbanismo:prediosCol`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22922
- **Extensión WGS84:** `[-66.256069, -17.422675, -66.207418, -17.350149]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_predioscol`).
[^metadata]: Metadatos de Urbanismo:prediosCol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predioscol/datapackage.json`).
