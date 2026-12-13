---
type: "Dataset"
title: "Unidades Hidrograficas de Informacion (UHI)"
description: "El mapa presenta las Unidades Hidrográficas de Información (UHI). En el Plan Plurinacional de Recursos Hídricos 2021-2025 (PPRH 2021-2025) se han discriminado diferentes tipos de Unidades Hidrográficas (UHs). En el PPRH 2021-2025 se definen a las unidades hidrográficas como áreas de drenaje limitad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/metadata.json"
    title: "Metadatos de infospie:layer_unidades_hidrograficas_de_informacio_uhi_03orw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hidrograficas de Informacion (UHI)"
    alt_label:
      - "infospie:layer_unidades_hidrograficas_de_informacio_uhi_03orw"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18530782
      sha256: "793156fa93b17913c4495abf91f4d850c1bf87145318e98aca8c0658b237a5d7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58437100
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2204457
      sha256: "37d28dd39f5e968ad39dbc15f3d624e734130efb00a4e7a333782851d3a6d812"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades Hidrograficas de Informacion (UHI)

El mapa presenta las Unidades Hidrográficas de Información (UHI). En el Plan Plurinacional de Recursos Hídricos 2021-2025 (PPRH 2021-2025) se han discriminado diferentes tipos de Unidades Hidrográficas (UHs). En el PPRH 2021-2025 se definen a las unidades hidrográficas como áreas de drenaje limitadas por líneas divisorias de aguas o (parteaguas). Las Unidades Hidrográficas de Información (UHI) tienen características interdepartamentales debido al drenaje natural, sujetos de desarrollo de estudios biofísicos y socioeconómicos con carácter estratégico. Son 51 Unidades Hidrográficas a Nivel Pfafstetter 1 y 2.

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_hidrograficas_de_informacio_uhi_03orw`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw`).
[^metadata]: Metadatos de infospie:layer_unidades_hidrograficas_de_informacio_uhi_03orw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_informacio_uhi_03orw/datapackage.json`).
