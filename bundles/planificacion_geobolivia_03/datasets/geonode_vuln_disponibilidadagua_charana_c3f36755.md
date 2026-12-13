---
type: "Dataset"
title: "Vuln disponibilidadagua charana"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/metadata.json"
    title: "Metadatos de geonode:vuln_disponibilidadagua_charana_c3f36755 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln disponibilidadagua charana"
    alt_label:
      - "geonode:vuln_disponibilidadagua_charana_c3f36755"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 204616
      sha256: "3acbfb881b5ee3d7b5ee768acc913a381440877c066bb33a176996915215683d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 643890
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63478
      sha256: "51e1d6158af57d6aa924402a98fbe1a7b5754c757d2c3e306dc7a26405daf28e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.467962, -18.03481, -68.766576, -17.299998]
---

# Vuln disponibilidadagua charana

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_disponibilidadagua_charana_c3f36755`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-69.467962, -18.03481, -68.766576, -17.299998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_charana_c3f36755`).
[^metadata]: Metadatos de geonode:vuln_disponibilidadagua_charana_c3f36755 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_charana_c3f36755/datapackage.json`).
