---
type: "Dataset"
title: "Biomasa Aérea (Mg/ha) en el Departamento de Beni"
description: "El mapa muestra la distribución de biomasa aérea en el departamento de Beni, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mitigaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Aérea (Mg/ha) en el Departamento de Beni"
    alt_label:
      - "infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 56835117
      sha256: "66d7581f51c43a119e537453d8e5c082b6175e2165231e5b67599a093d1f5f31"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 765422264
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43365596
      sha256: "123f2dea227bd053b66bea1a55b77aa4d30fa118a00432e01906bb536f759445"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.562182, -16.491651, -61.515744, -10.381218]
---

# Biomasa Aérea (Mg/ha) en el Departamento de Beni

El mapa muestra la distribución de biomasa aérea en el departamento de Beni, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 883660
- **Extensión WGS84:** `[-67.562182, -16.491651, -61.515744, -10.381218]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_dd5b99fc9a2b`).
[^metadata]: Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_beni_isemz/datapackage.json`).
