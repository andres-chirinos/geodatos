---
type: "Dataset"
title: "Vulnerabilidad en el Componente de Disponibilidad de Alimentos en el Marco de la Seguridad Alimentaria (ICA - 2020)"
description: "La vulnerabilidad en el componente de disponibilidad se refiere a la susceptibilidad de los hogares o individuos a enfrentar dificultades en el acceso suficiente y constante a alimentos en su entorno. Este concepto, en el contexto de los Indicadores de Contexto de Seguridad Alimentaria (ICA - 2020)…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad en el Componente de Disponibilidad de Alimentos en el Marco de la Seguridad Alimentaria (ICA - 2020)"
    alt_label:
      - "infospie:layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6252692
      sha256: "a4640d451e18be1579dea6e2c0a16fe567fbfec4f061de7bcce36754ad27956f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20380101
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1166493
      sha256: "92539c4b763097324d8a46cbba6349c55615174741e79f9fece92acec2e2893e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Vulnerabilidad en el Componente de Disponibilidad de Alimentos en el Marco de la Seguridad Alimentaria (ICA - 2020)

La vulnerabilidad en el componente de disponibilidad se refiere a la susceptibilidad de los hogares o individuos a enfrentar dificultades en el acceso suficiente y constante a alimentos en su entorno. Este concepto, en el contexto de los Indicadores de Contexto de Seguridad Alimentaria (ICA - 2020), examina la cantidad y calidad de alimentos accesibles a una población, así como la estabilidad en el suministro de estos recursos.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_componente_de_cda46ee0df2f`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_componente_de_disponibilidad_s8nfyl/datapackage.json`).
