---
type: "Dataset"
title: "Subestaciones Eléctricas del SIN"
description: "En el Sistema Interconectado Nacional (SIN) de Bolivia en 2023, las subestaciones eléctricas jugaron un papel crucial en la distribución y transmisión de energía eléctrica a nivel nacional. Estas infraestructuras facilitaron la interconexión de diferentes regiones del país, asegurando la estabilida…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/metadata.json"
    title: "Metadatos de infospie:layer_subestaciones_electricas_del_sin_x7z7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones Eléctricas del SIN"
    alt_label:
      - "infospie:layer_subestaciones_electricas_del_sin_x7z7"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17851
      sha256: "3612eac17cde61cad50e988bc63800372fc00ac798590f042f7cdd316be3c17a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 74854
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26775
      sha256: "797a4193595898f564a204c56da10a588e84697279d35de3c86c005855d2181c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.707287, -62.519399, -13.747522]
---

# Subestaciones Eléctricas del SIN

En el Sistema Interconectado Nacional (SIN) de Bolivia en 2023, las subestaciones eléctricas jugaron un papel crucial en la distribución y transmisión de energía eléctrica a nivel nacional. Estas infraestructuras facilitaron la interconexión de diferentes regiones del país, asegurando la estabilidad y eficiencia del suministro eléctrico. La expansión y modernización de las subestaciones fueron prioritarias para mejorar la capacidad de transmisión, integrar energías renovables y responder a las demandas crecientes de energía en diversas zonas del territorio boliviano.

## Ficha técnica

- **Capa original:** `infospie:layer_subestaciones_electricas_del_sin_x7z7`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 226
- **Extensión WGS84:** `[-69.034084, -22.707287, -62.519399, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_subestaciones_electricas_del_sin_x7z7`).
[^metadata]: Metadatos de infospie:layer_subestaciones_electricas_del_sin_x7z7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_subestaciones_electricas_del_sin_x7z7/datapackage.json`).
