---
type: "Dataset"
title: "Índice de Progreso Social (IPS) Departamental - Indicador de Acceso a Información y Comunicaciones"
description: "El mapa muestra el componente Acceso a Información y Comunicaciones del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa el acceso de la población a tecnologías de información, comunicación y recursos di…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_19htm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) Departamental - Indicador de Acceso a Información y Comunicaciones"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips_departamental__indi_19htm"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2223270
      sha256: "081872e1e14bebc3ab2782d969463d664aba281996f96fc1f67bfe8de3cfc00d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6398524
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 327931
      sha256: "1b2999123a2673f19d465849eccc22c4a8caa0902c60c7b641f2e51695c22735"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) Departamental - Indicador de Acceso a Información y Comunicaciones

El mapa muestra el componente Acceso a Información y Comunicaciones del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Fundamentos del Bienestar. Este componente evalúa el acceso de la población a tecnologías de información, comunicación y recursos digitales en cada departamento mediante indicadores relacionados con la calidad educativa, conectividad móvil, acceso a internet y uso de computadoras.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips_departamental__indi_19htm`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_c52957c072fe`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_19htm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_19htm/datapackage.json`).
