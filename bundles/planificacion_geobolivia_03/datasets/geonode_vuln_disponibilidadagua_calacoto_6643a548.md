---
type: "Dataset"
title: "Vuln disponibilidadagua calacoto"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/metadata.json"
    title: "Metadatos de geonode:vuln_disponibilidadagua_calacoto_6643a548 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln disponibilidadagua calacoto"
    alt_label:
      - "geonode:vuln_disponibilidadagua_calacoto_6643a548"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 798233
      sha256: "8ab2b885fdfe671aa98a78f2deb58ad01cd0a3456d78b09abc58367324189a36"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2682889
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 178556
      sha256: "92275897a72d3001652b0d3bb62b622720ce1bcc7de764ffbfc432aa693c1dbd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172522, -18.050041, -68.393402, -17.143467]
---

# Vuln disponibilidadagua calacoto

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_disponibilidadagua_calacoto_6643a548`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-69.172522, -18.050041, -68.393402, -17.143467]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_disponibilidadagua_calacoto_6643a548`).
[^metadata]: Metadatos de geonode:vuln_disponibilidadagua_calacoto_6643a548 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_disponibilidadagua_calacoto_6643a548/datapackage.json`).
