---
type: "Dataset"
title: "Cuencas de Planificación - Sistema TDPS"
description: "El Plan Director Global Binacional define cuatro cuencas para la planificación de los recursos hídricos."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/metadata.json"
    title: "Metadatos de geonode:agu_cue_pla_b75bb947 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas de Planificación - Sistema TDPS"
    alt_label:
      - "geonode:agu_cue_pla_b75bb947"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8034678
      sha256: "25f956ced08f4bcd2fd3f9a81334f41680bff1b202f2e4456a054ec891cc9361"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17763920
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 329453
      sha256: "9af7d849cebd3bc4a61c886f726a64d84c2741b805c016e516e939dc8e78775c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118759, -20.231673, -66.344683, -14.057225]
---

# Cuencas de Planificación - Sistema TDPS

El Plan Director Global Binacional define cuatro cuencas para la planificación de los recursos hídricos.

## Ficha técnica

- **Capa original:** `geonode:agu_cue_pla_b75bb947`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-71.118759, -20.231673, -66.344683, -14.057225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_cue_pla_b75bb947`).
[^metadata]: Metadatos de geonode:agu_cue_pla_b75bb947 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_cue_pla_b75bb947/datapackage.json`).
