---
type: "Dataset"
title: "Ubicación de Estación y Control en Bolivia, Julio (2020)"
description: "Información geoespacial de las ubicaciones de estación y control que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/metadata.json"
    title: "Metadatos de geonode:est_de_control_o_trans_2020_1777561d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Estación y Control en Bolivia, Julio (2020)"
    alt_label:
      - "geonode:est_de_control_o_trans_2020_1777561d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3631
      sha256: "be67fcad3612222c68d4436a52c4476e9e2f7355170647c36ae6e2e1b82bb53f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4130
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21060
      sha256: "05134faa3ccc9587af463a01b92bb7fc6017207931a052e33a48e6283b190dda"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.585591, -22.170361, -62.018204, -16.221681]
---

# Ubicación de Estación y Control en Bolivia, Julio (2020)

Información geoespacial de las ubicaciones de estación y control que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia.

## Ficha técnica

- **Capa original:** `geonode:est_de_control_o_trans_2020_1777561d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.585591, -22.170361, -62.018204, -16.221681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_est_de_control_o_trans_2020_1777561d`).
[^metadata]: Metadatos de geonode:est_de_control_o_trans_2020_1777561d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_est_de_control_o_trans_2020_1777561d/datapackage.json`).
