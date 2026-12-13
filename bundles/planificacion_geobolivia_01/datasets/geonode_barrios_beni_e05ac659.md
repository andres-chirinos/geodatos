---
type: "Dataset"
title: "Localización de Barrios Departamento del Beni, Bolivia (2018)"
description: "Información geoespacial de los barrios de 5 principales poblaciones en el departamento de Beni: Trinidad, Reyes, Yucumo, San Ignacio de Moxos, Santa Ana de Yacuma, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrifi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/metadata.json"
    title: "Metadatos de geonode:barrios_beni_e05ac659 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Barrios Departamento del Beni, Bolivia (2018)"
    alt_label:
      - "geonode:barrios_beni_e05ac659"
      - "geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28891
      sha256: "6f4088d9832365d271d8c80ca15c1870588f8e3da0bfb3c8cfc03d5f7ab531ed"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109064
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34030
      sha256: "5024d95ea082242c98609c59941fdf6a1f17fc1a4af0b4409061dc8d2c1dd1a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.349878, -15.158568, -64.843806, -13.733151]
---

# Localización de Barrios Departamento del Beni, Bolivia (2018)

Información geoespacial de los barrios de 5 principales poblaciones en el departamento de Beni: Trinidad, Reyes, Yucumo, San Ignacio de Moxos, Santa Ana de Yacuma, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:barrios_beni_e05ac659`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 162
- **Extensión WGS84:** `[-67.349878, -15.158568, -64.843806, -13.733151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_barrios_beni_e05ac659`).
[^metadata]: Metadatos de geonode:barrios_beni_e05ac659 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_barrios_beni_e05ac659/datapackage.json`).
