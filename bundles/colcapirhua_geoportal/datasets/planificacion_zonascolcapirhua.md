---
type: "Dataset"
title: "zonasColcapirhua"
description: "Layer-Group type layer: Planificacion:zonasColcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/metadata.json"
    title: "Metadatos de Planificacion:zonasColcapirhua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonasColcapirhua"
    alt_label:
      - "Planificacion:zonasColcapirhua"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9331
      sha256: "113cb84defe0fc2a710739fce654142cdf301384a8e20357b13de7423578fba3"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24470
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256601, -17.422902, -66.207293, -17.349886]
---

# zonasColcapirhua

Layer-Group type layer: Planificacion:zonasColcapirhua

## Ficha técnica

- **Capa original:** `Planificacion:zonasColcapirhua`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.256601, -17.422902, -66.207293, -17.349886]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_zonascolcapirhua`).
[^metadata]: Metadatos de Planificacion:zonasColcapirhua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_zonascolcapirhua/datapackage.json`).
