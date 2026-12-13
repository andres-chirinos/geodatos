---
type: "Dataset"
title: "Provincia frente frío 31/07/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/metadata.json"
    title: "Metadatos de geonode:provincia_frentefrio_31072019_c4c6c78f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Provincia frente frío 31/07/2019"
    alt_label:
      - "geonode:provincia_frentefrio_31072019_c4c6c78f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1767812
      sha256: "f50dd93faed554c8bfcf61e75c36eaed9bcf58d0293d1b338ad2b390b32c5a22"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5403790
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 211446
      sha256: "d7511685e1cd2f5558ce2120581365334e6c1f8474c8d8e94b2e9e068f498342"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.562182, -22.882762, -58.870367, -11.927806]
---

# Provincia frente frío 31/07/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:provincia_frentefrio_31072019_c4c6c78f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-67.562182, -22.882762, -58.870367, -11.927806]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincia_frentefrio_31072019_c4c6c78f`).
[^metadata]: Metadatos de geonode:provincia_frentefrio_31072019_c4c6c78f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_frentefrio_31072019_c4c6c78f/datapackage.json`).
