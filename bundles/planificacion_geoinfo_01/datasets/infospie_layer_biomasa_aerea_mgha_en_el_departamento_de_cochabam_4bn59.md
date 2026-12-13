---
type: "Dataset"
title: "Biomasa Aérea (Mg/ha) en el Departamento de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/metadata.json"
    title: "Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Biomasa Aérea (Mg/ha) en el Departamento de Cochabamba"
    alt_label:
      - "infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14663543
      sha256: "c8e25e7869f5e51c18c9457f625e031ca435aa54b29201886c82c8c51295fad1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 180978971
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21376392
      sha256: "e25984aaeeebab11828a997e1f456459c17ea4053bfb604b2da114ad6ebee6f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005864, -18.681806, -64.234106, -15.779917]
---

# Biomasa Aérea (Mg/ha) en el Departamento de Cochabamba

El mapa muestra la distribución de biomasa aérea en el departamento de Cochabamba, expresada en megagramos por hectárea (Mg/ha), identificando el carbono almacenado en los ecosistemas forestales como base para el análisis de conservación forestal, captura de carbono y planificación de medidas de mitigación y financiamiento climático.

## Ficha técnica

- **Capa original:** `infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 177536
- **Extensión WGS84:** `[-67.005864, -18.681806, -64.234106, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_biomasa_aerea_mgha_en_el_departame_c1ad3531df8a`).
[^metadata]: Metadatos de infospie:layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_biomasa_aerea_mgha_en_el_departamento_de_cochabam_4bn59/datapackage.json`).
