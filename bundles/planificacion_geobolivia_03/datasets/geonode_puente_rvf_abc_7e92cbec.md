---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (2020)"
description: "Información geoespacial sobre la localización de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente. Los puentes son construcciones que permiten sal…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/metadata.json"
    title: "Metadatos de geonode:puente_rvf_abc_7e92cbec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia (2020)"
    alt_label:
      - "geonode:puente_rvf_abc_7e92cbec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52084
      sha256: "88b90216f65a50043c15a54c4c3a39cce7f62a2afd398e522d94f6b036a61fa2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 220754
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33764
      sha256: "047cfa43984cefffa88625d38261544a72c1984c636f5c09351623728c7385ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321227, -22.717821, -58.431125, -10.962107]
---

# Puentes de la Red Vial Fundamental de Bolivia (2020)

Información geoespacial sobre la localización de puentes que forman parte de la red vial fundamental del país, de tipo punto ubicado en la mitad del puente, aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Tecnica, actualizado hasta diciembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:puente_rvf_abc_7e92cbec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.321227, -22.717821, -58.431125, -10.962107]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_7e92cbec`).
[^metadata]: Metadatos de geonode:puente_rvf_abc_7e92cbec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_7e92cbec/datapackage.json`).
