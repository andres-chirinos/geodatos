---
type: "Dataset"
title: "Amenza sequia calacoto"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/metadata.json"
    title: "Metadatos de geonode:amenza_sequia_calacoto_f65a456d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenza sequia calacoto"
    alt_label:
      - "geonode:amenza_sequia_calacoto_f65a456d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26531
      sha256: "588cde4a6394fb513ee70e3311cb0b6a35a5cbb06517bb6d2d377fcf59115a05"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58697
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40981
      sha256: "20b60f0380cc998095960abfb1e1d7c5b885a2f91910803ed9b58c705cfb90b5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172522, -18.050041, -68.393402, -17.143467]
---

# Amenza sequia calacoto

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenza_sequia_calacoto_f65a456d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.172522, -18.050041, -68.393402, -17.143467]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenza_sequia_calacoto_f65a456d`).
[^metadata]: Metadatos de geonode:amenza_sequia_calacoto_f65a456d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenza_sequia_calacoto_f65a456d/datapackage.json`).
