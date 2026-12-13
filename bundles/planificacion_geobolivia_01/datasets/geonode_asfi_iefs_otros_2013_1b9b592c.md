---
type: "Dataset"
title: "Ubicación de otras entidades financieras en Bolivia (2013)"
description: "Información geoespacial de la distribución espacial de los puntos de atención agencias, oficinas y sucursales de otro tipo de entidades financieras (leasing, administradoras privadas entre otras) en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualiza…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/metadata.json"
    title: "Metadatos de geonode:asfi_iefs_otros_2013_1b9b592c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de otras entidades financieras en Bolivia (2013)"
    alt_label:
      - "geonode:asfi_iefs_otros_2013_1b9b592c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6323
      sha256: "35a6c90704bca43bbecf03c68d50e6ef2ac820d8e566a4c01bc7223fc4645b7c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10257
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23109
      sha256: "ee0f252f9b4853466991a0235a32acfc523e7bde571bd13b7c836725869e3350"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.756983, -21.535169, -63.0, -11.017736]
---

# Ubicación de otras entidades financieras en Bolivia (2013)

Información geoespacial de la distribución espacial de los puntos de atención agencias, oficinas y sucursales de otro tipo de entidades financieras (leasing, administradoras privadas entre otras) en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_iefs_otros_2013_1b9b592c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.756983, -21.535169, -63.0, -11.017736]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asfi_iefs_otros_2013_1b9b592c`).
[^metadata]: Metadatos de geonode:asfi_iefs_otros_2013_1b9b592c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asfi_iefs_otros_2013_1b9b592c/datapackage.json`).
