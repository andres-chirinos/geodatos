---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (2021)"
description: "Información geoespacial sobre la localización de puentes que forman parte de la red vial fundamental del país (de tipo linea), aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente, la coordenadas geográficas latitud y longitud. Los puentes son construcciones…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/metadata.json"
    title: "Metadatos de geonode:puente_rvf_abc_2021_64350afb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes de la Red Vial Fundamental de Bolivia (2021)"
    alt_label:
      - "geonode:puente_rvf_abc_2021_64350afb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 72951
      sha256: "6d2fa90434f022d15804c1b52469969787415a51be4f093e404ddd9a856bbf8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 303244
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30028
      sha256: "5fe34904cb7de5f499ba1e393f87ca770db67a8f05a94d42b18a79883ffa6003"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# Puentes de la Red Vial Fundamental de Bolivia (2021)

Información geoespacial sobre la localización de puentes que forman parte de la red vial fundamental del país (de tipo linea), aproximadamente son 776 puentes, la longitud esta en metros, se menciona el nombre del puente, la coordenadas geográficas latitud y longitud. Los puentes son construcciones que permiten salvar los accidentes geográficos para una mejor estructuración del territorio nacional. Información administrada por la Administradora Boliviana de Carreteras (ABC), elaborada por la Gerencia Nacional Técnica, dato de la gestión 2021.

## Ficha técnica

- **Capa original:** `geonode:puente_rvf_abc_2021_64350afb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puente_rvf_abc_2021_64350afb`).
[^metadata]: Metadatos de geonode:puente_rvf_abc_2021_64350afb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puente_rvf_abc_2021_64350afb/datapackage.json`).
