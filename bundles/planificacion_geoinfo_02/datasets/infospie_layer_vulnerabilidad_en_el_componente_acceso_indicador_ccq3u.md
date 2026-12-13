---
type: "Dataset"
title: "Vulnerabilidad en el componente acceso - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\""
description: "La vulnerabilidad en el componente acceso se refiere a la susceptibilidad para acceder de manera constante y suficiente a alimentos nutritivos y seguros, dado un contexto específico. En el marco de los Indicadores de Contexto de Seguridad Alimentaria (ICA - 2020), esta vulnerabilidad se evalúa cons…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_en_el_componente_acceso__indicador_ccq3u en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad en el componente acceso - Indicadores de Contexto de Seguridad Alimentaria \"ICA - 2020\""
    alt_label:
      - "infospie:layer_vulnerabilidad_en_el_componente_acceso__indicador_ccq3u"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7897104
      sha256: "6a65035913df755e229c0f83af9ce80e9d20d7d48d405a1b381e536b06e4f803"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26656431
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2011695
      sha256: "e580e7bba38c29e0f6563a2e25139a03b7f198847f9ad3fc5d294077c54d2c96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Vulnerabilidad en el componente acceso - Indicadores de Contexto de Seguridad Alimentaria "ICA - 2020"

La vulnerabilidad en el componente acceso se refiere a la susceptibilidad para acceder de manera constante y suficiente a alimentos nutritivos y seguros, dado un contexto específico. En el marco de los Indicadores de Contexto de Seguridad Alimentaria (ICA - 2020), esta vulnerabilidad se evalúa considerando factores socioeconómicos, geográficos, y políticos que pueden limitar o facilitar dicho acceso.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_en_el_componente_acceso__indicador_ccq3u`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 749
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_ac_2eb09944ba1a`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_en_el_componente_acceso__indicador_ccq3u en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_acceso_indicador_ccq3u/datapackage.json`).
