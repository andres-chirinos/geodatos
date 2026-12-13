---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Camino, Bolivia"
description: "Información geoespacial de la red vial en el área del Plan Director de la Cuenca del Río Mizque, información generada a partir de las Cartas Topográficas del IGM. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/metadata.json"
    title: "Metadatos de geonode:criomizque_camino_c77c56f0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Camino, Bolivia"
    alt_label:
      - "geonode:criomizque_camino_c77c56f0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2661909
      sha256: "35cbc929e631b8fc079d9589e365f8a88122ea0989d12a031bf8c8b257cb9aa6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6663521
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 709070
      sha256: "6b9d7535cf61cbfc4f6f4152e80810560f5489ea3c65e88a6c9fcafa93b9c528"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.7911, -18.733425, -64.114324, -17.495763]
---

# Plan Director Cuenca Río Mizque - Camino, Bolivia

Información geoespacial de la red vial en el área del Plan Director de la Cuenca del Río Mizque, información generada a partir de las Cartas Topográficas del IGM. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_camino_c77c56f0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3505
- **Extensión WGS84:** `[-65.7911, -18.733425, -64.114324, -17.495763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_camino_c77c56f0`).
[^metadata]: Metadatos de geonode:criomizque_camino_c77c56f0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_camino_c77c56f0/datapackage.json`).
