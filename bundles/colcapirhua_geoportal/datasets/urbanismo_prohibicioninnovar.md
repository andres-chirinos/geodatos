---
type: "Dataset"
title: "prohibicionInnovar"
description: "Layer-Group type layer: Urbanismo:prohibicionInnovar"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/metadata.json"
    title: "Metadatos de Urbanismo:prohibicionInnovar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "prohibicionInnovar"
    alt_label:
      - "Urbanismo:prohibicionInnovar"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12028
      sha256: "f918712bb1ba9180b55a72d13d3d1e4fe19bc87c1aed9ca86dd9219713af8e58"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37443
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.246788, -17.405565, -66.213565, -17.368315]
---

# prohibicionInnovar

Layer-Group type layer: Urbanismo:prohibicionInnovar

## Ficha técnica

- **Capa original:** `Urbanismo:prohibicionInnovar`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-66.246788, -17.405565, -66.213565, -17.368315]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_prohibicioninnovar`).
[^metadata]: Metadatos de Urbanismo:prohibicionInnovar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_prohibicioninnovar/datapackage.json`).
