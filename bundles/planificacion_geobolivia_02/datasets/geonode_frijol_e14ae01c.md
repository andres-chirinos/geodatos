---
type: "Dataset"
title: "Producción de Frijol en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados del Departamento. La zona de producción potencial del cultivo, se ubica en la zona de los Yungas del Norte, hacia el norte y nor-oeste. Los municipios de Apolo, Inquisivi, Guanay…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/metadata.json"
    title: "Metadatos de geonode:frijol_e14ae01c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Frijol en el Departamento de La Paz"
    alt_label:
      - "geonode:frijol_e14ae01c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 712963
      sha256: "952861e6a78e0da6c801d76655cf39058103865132abfca892b9cc206a94b1d1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1909657
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124264
      sha256: "931454fb16501900b59366e7a0ee1bb4f63b7d96a4eca8754aca15f434ddca55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211988, -17.63193, -66.732113, -11.849681]
---

# Producción de Frijol en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, Yungas del Norte y los Valles Cerrados del Departamento. La zona de producción potencial del cultivo, se ubica en la zona de los Yungas del Norte, hacia el norte y nor-oeste. Los municipios de Apolo, Inquisivi, Guanay y Mocomoco, son los principales en la producción de Frijol, alcanzando al con 81 % del total. Sin embargo, sobresale como mayor productor el municipio de Apolo, cuya producción es el 47 % de manera individual.

## Ficha técnica

- **Capa original:** `geonode:frijol_e14ae01c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-69.211988, -17.63193, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frijol_e14ae01c`).
[^metadata]: Metadatos de geonode:frijol_e14ae01c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frijol_e14ae01c/datapackage.json`).
