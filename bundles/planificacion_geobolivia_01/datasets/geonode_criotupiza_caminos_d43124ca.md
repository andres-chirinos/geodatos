---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Caminos, Bolivia"
description: "Información geoespacial de la red vial en el área del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/metadata.json"
    title: "Metadatos de geonode:criotupiza_caminos_d43124ca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Caminos, Bolivia"
    alt_label:
      - "geonode:criotupiza_caminos_d43124ca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 428184
      sha256: "5d30a4cc73ab2d693f5c7e28a986602f88dfd132876a052e22d7335330fd8bf8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1099731
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136164
      sha256: "9b423fd60ec577ae20b9e5a40465c06181d12e53892a7dd3d238bbcfa45d1292"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.450943, -21.524656, -65.646786, -21.022922]
---

# Plan Director Cuenca Río Tupiza - Caminos, Bolivia

Información geoespacial de la red vial en el área del Plan Director de la Cuenca del Río Tupiza. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_caminos_d43124ca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1080
- **Extensión WGS84:** `[-66.450943, -21.524656, -65.646786, -21.022922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_caminos_d43124ca`).
[^metadata]: Metadatos de geonode:criotupiza_caminos_d43124ca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_caminos_d43124ca/datapackage.json`).
