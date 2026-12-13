---
type: "Dataset"
title: "Distritos Municipales de Sacaba Departamento de Cochabamba, Bolivia"
description: "Informe geoespacial de los límites referenciales de los distritos municipales de Sacaba del departamento de Cochabamba, se observa los distritos urbanos y rurales."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/metadata.json"
    title: "Metadatos de geonode:distrito_municipal_sacaba_cba_28ce2bca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipales de Sacaba Departamento de Cochabamba, Bolivia"
    alt_label:
      - "geonode:distrito_municipal_sacaba_cba_28ce2bca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38186
      sha256: "98479020f450530c32e9fbb8957daa51f5ec3df5c8a74deadd72624193107926"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114352
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45076
      sha256: "dff18d315a6a708ee2789588109b6bbc669296a7ed7ba2e75609559d9383371b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.257295, -17.510496, -65.690858, -16.762685]
---

# Distritos Municipales de Sacaba Departamento de Cochabamba, Bolivia

Informe geoespacial de los límites referenciales de los distritos municipales de Sacaba del departamento de Cochabamba, se observa los distritos urbanos y rurales.

## Ficha técnica

- **Capa original:** `geonode:distrito_municipal_sacaba_cba_28ce2bca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.257295, -17.510496, -65.690858, -16.762685]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_sacaba_cba_28ce2bca`).
[^metadata]: Metadatos de geonode:distrito_municipal_sacaba_cba_28ce2bca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_sacaba_cba_28ce2bca/datapackage.json`).
