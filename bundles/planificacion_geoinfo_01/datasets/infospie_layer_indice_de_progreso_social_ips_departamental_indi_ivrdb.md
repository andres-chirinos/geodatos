---
type: "Dataset"
title: "Índice de Progreso Social (IPS) Departamental - Indicador de Libertad Personal y de Elección"
description: "El mapa muestra el componente Libertad Personal y de Elección del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Oportunidades. Este componente evalúa las condiciones que permiten a las personas ejercer libremente sus decisiones de vida en cada depart…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/metadata.json"
    title: "Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_ivrdb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Progreso Social (IPS) Departamental - Indicador de Libertad Personal y de Elección"
    alt_label:
      - "infospie:layer_indice_de_progreso_social_ips_departamental__indi_ivrdb"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2223269
      sha256: "a86e5afd1f36bb8a3e8cc7b200593a9792707f6858817c62895fa8976c4697c4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6398522
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 328670
      sha256: "8ea0d9476c59646cc21c70d087c5fd92644d6842a60b644122de61cd102f757e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Progreso Social (IPS) Departamental - Indicador de Libertad Personal y de Elección

El mapa muestra el componente Libertad Personal y de Elección del Índice de Progreso Social (IPS) a nivel departamental en Bolivia, perteneciente a la dimensión Oportunidades. Este componente evalúa las condiciones que permiten a las personas ejercer libremente sus decisiones de vida en cada departamento mediante indicadores relacionados con empleo vulnerable, libertad individual, matrimonio temprano, embarazo adolescente, planificación familiar y violencia familiar.

## Ficha técnica

- **Capa original:** `infospie:layer_indice_de_progreso_social_ips_departamental__indi_ivrdb`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_indice_de_progreso_social_ips_depa_65db9c54b6bf`).
[^metadata]: Metadatos de infospie:layer_indice_de_progreso_social_ips_departamental__indi_ivrdb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_indice_de_progreso_social_ips_departamental_indi_ivrdb/datapackage.json`).
