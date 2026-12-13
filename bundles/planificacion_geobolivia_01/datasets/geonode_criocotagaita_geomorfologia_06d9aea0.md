---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Geomorfologia, Bolivia"
description: "Información geoespacial de la geomorfología de la superficie terrestre en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/metadata.json"
    title: "Metadatos de geonode:criocotagaita_geomorfologia_06d9aea0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Geomorfologia, Bolivia"
    alt_label:
      - "geonode:criocotagaita_geomorfologia_06d9aea0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 286004
      sha256: "1bc3b7d77653718c70358f78dacccbb508ebb721182166407737a1a32d8de0a7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 694839
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147158
      sha256: "bee2155ed26409b306c5182d61df310978209a1599fdf500b96fc2bb46d5bccd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.369667, -21.375014, -65.416008, -20.295408]
---

# Plan Director Cuenca Río Cotagaita - Geomorfologia, Bolivia

Información geoespacial de la geomorfología de la superficie terrestre en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_geomorfologia_06d9aea0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-66.369667, -21.375014, -65.416008, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocotagaita_geomorfologia_06d9aea0`).
[^metadata]: Metadatos de geonode:criocotagaita_geomorfologia_06d9aea0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocotagaita_geomorfologia_06d9aea0/datapackage.json`).
