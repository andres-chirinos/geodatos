---
type: "Dataset"
title: "Área Natural de Manejo Integrado Rincón del Tigre y Cajones - GAM Caranavi"
description: "Información geográfica del Área Natural de Manejo Integrado Rincón del Tigre y Cajones, creada a través de la Ley Autonómica Municipal Nº 17/2021 de fecha 22 de abril de 2021. Categorizada como Área Natural de Manejo Integrado (ANMI), con el objeto de mantener la dinámica hidrológica, protegiendo d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_ricon_del_tigre_26b8486f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Rincón del Tigre y Cajones - GAM Caranavi"
    alt_label:
      - "geonode:mmaya_apm_ricon_del_tigre_26b8486f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30339
      sha256: "13d128c22a4f31cf988dcb0b21872a2ad30e67e2c670197422771cc4eec478f7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84790
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33071
      sha256: "cb4ee86586260a81cafff3280a0efbebbf0d6a2f3e560abf525d4b96b7e26218"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.626071, -16.058421, -67.443685, -15.957222]
---

# Área Natural de Manejo Integrado Rincón del Tigre y Cajones - GAM Caranavi

Información geográfica del Área Natural de Manejo Integrado Rincón del Tigre y Cajones, creada a través de la Ley Autonómica Municipal Nº 17/2021 de fecha 22 de abril de 2021. Categorizada como Área Natural de Manejo Integrado (ANMI), con el objeto de mantener la dinámica hidrológica, protegiendo de forma permanente las cabeceras de cuenca y los cursos de agua que nacen y/o atraviesan los territorios de Cajones y Rincón del Tigre, conservando las capacidades de uso que tienen las comunidades.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_ricon_del_tigre_26b8486f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-67.626071, -16.058421, -67.443685, -15.957222]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_apm_ricon_del_tigre_26b8486f`).
[^metadata]: Metadatos de geonode:mmaya_apm_ricon_del_tigre_26b8486f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_apm_ricon_del_tigre_26b8486f/datapackage.json`).
