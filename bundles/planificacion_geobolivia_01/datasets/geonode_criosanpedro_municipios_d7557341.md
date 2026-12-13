---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Municipios, Bolivia"
description: "Información geoespacial de los 19 municipios que conforman la cuenca del río San Pedro. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/metadata.json"
    title: "Metadatos de geonode:criosanpedro_municipios_d7557341 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Municipios, Bolivia"
    alt_label:
      - "geonode:criosanpedro_municipios_d7557341"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 384596
      sha256: "019f3a8b9bc3fbe5ce2659d06c3c4aef412a4e940de2024983d04671ad42f2b1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1130809
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 115947
      sha256: "cff82e886a293457c3e53021d77fe9eb739c1954c00005fe459590365cff2019"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.004171, -19.245982, -65.164365, -17.683335]
---

# Plan Director Cuenca Río San Pedro - Municipios, Bolivia

Información geoespacial de los 19 municipios que conforman la cuenca del río San Pedro. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criosanpedro_municipios_d7557341`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-67.004171, -19.245982, -65.164365, -17.683335]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criosanpedro_municipios_d7557341`).
[^metadata]: Metadatos de geonode:criosanpedro_municipios_d7557341 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criosanpedro_municipios_d7557341/datapackage.json`).
