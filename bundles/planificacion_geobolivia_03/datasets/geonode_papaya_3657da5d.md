---
type: "Dataset"
title: "Producción de Papaya en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en gran medida al este de la zona de los Yungas del Norte. Los municipios de Palos Blancos y Teoponte represe…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/metadata.json"
    title: "Metadatos de geonode:papaya_3657da5d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Papaya en el Departamento de La Paz"
    alt_label:
      - "geonode:papaya_3657da5d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 574056
      sha256: "d9ba644783380fc92e5c0af9b636032a53a5c2033fdc1537e263bfc1d9ab5213"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1463770
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99526
      sha256: "58b72221f0b026ecd912ef14d0245045026a798d59fc5e41892893caac9d87b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -17.312575, -66.732113, -11.849681]
---

# Producción de Papaya en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en gran medida al este de la zona de los Yungas del Norte. Los municipios de Palos Blancos y Teoponte representan los municipios con mayor producción de papaya, con 97% del total. El municipio de Palos Blancos es el municipio con la mayor producción de papaya y sobresale en comparación a los otros municipios por su alto porcentaje de producción a nivel departamental (62%).

## Ficha técnica

- **Capa original:** `geonode:papaya_3657da5d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.115222, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papaya_3657da5d`).
[^metadata]: Metadatos de geonode:papaya_3657da5d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papaya_3657da5d/datapackage.json`).
