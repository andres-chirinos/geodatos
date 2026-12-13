---
type: "Dataset"
title: "predios"
description: "Predios del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_predios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_predios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/metadata.json"
    title: "Metadatos de Urbanismo:predios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predios"
    alt_label:
      - "Urbanismo:predios"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_predios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_predios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2393328
      sha256: "cf774ce631cc5bb4d1fbdab15fe9ddbd3bd3ea63fc73e86ae1641e19bccc26ae"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_predios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10758718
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256069, -17.422675, -66.207418, -17.350056]
---

# predios

Predios del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Urbanismo:predios`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_predios`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_predios)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 21939
- **Extensión WGS84:** `[-66.256069, -17.422675, -66.207418, -17.350056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_predios) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_predios`).
[^metadata]: Metadatos de Urbanismo:predios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_predios/datapackage.json`).
