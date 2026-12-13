---
type: "Dataset"
title: "otbsLimites"
description: "Layer-Group type layer: Planificacion:otbsLimites"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/metadata.json"
    title: "Metadatos de Planificacion:otbsLimites en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "otbsLimites"
    alt_label:
      - "Planificacion:otbsLimites"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51593
      sha256: "9bf1c32cbc19b45f359b6f98f47deb786b860ba9beeb8d86e968d62db1e70669"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 181539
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.255344, -17.427852, -66.207287, -17.349975]
---

# otbsLimites

Layer-Group type layer: Planificacion:otbsLimites

## Ficha técnica

- **Capa original:** `Planificacion:otbsLimites`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 74
- **Extensión WGS84:** `[-66.255344, -17.427852, -66.207287, -17.349975]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_otbslimites`).
[^metadata]: Metadatos de Planificacion:otbsLimites en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_otbslimites/datapackage.json`).
