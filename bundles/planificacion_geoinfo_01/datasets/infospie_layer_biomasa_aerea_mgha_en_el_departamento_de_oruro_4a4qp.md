---
type: "Dataset"
title: "Biomasa Aérea (Mg/ha) en el Departamento de Oruro"
description: "El mapa muestra la distribución de biomasa aérea en el departamento de Cochabamba, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Aérea (Mg/ha) en el Departamento de Oruro"
    alt_label:
      - "infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12605963
      sha256: "7e2f3f0ac7839770e7ed239da385a9c2818051c700578b759e9e068d986c3abe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 156406098
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17649020
      sha256: "cc34caf55b3e8aa9586f394ba60fb7774610711e064a901f8805285ccc19edd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.146065, -19.88671, -66.089559, -17.326787]
---

# Biomasa Aérea (Mg/ha) en el Departamento de Oruro

El mapa muestra la distribución de biomasa aérea en el departamento de Cochabamba, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 120543
- **Extensión WGS84:** `[-69.146065, -19.88671, -66.089559, -17.326787]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_231c7ba016a1`).
[^metadata]: Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_oruro_4a4qp/datapackage.json`).
