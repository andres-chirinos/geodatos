---
type: "Dataset"
title: "Fuerza Especial de Lucha Contra la Violencia (FELCV) 2015, Bolivia"
description: "Información geoespacial de la Fuerza Especial de Lucha Contra la Violencia (FELCV), que se localizan en el territorio nacional, la FELCV tiene la obligación de recibir tu denuncia en caso de violencia hacia las mujeres ya que es la división especializada de la policía encargada de la prevención, au…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/metadata.json"
    title: "Metadatos de geonode:felcv_2015_04dd8a07 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fuerza Especial de Lucha Contra la Violencia (FELCV) 2015, Bolivia"
    alt_label:
      - "geonode:felcv_2015_04dd8a07"
      - "geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11891
      sha256: "3dcd720341ff5e029fad581935f238c8f419e62831af6f3a7cb77e2356f0bed9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46897
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22688
      sha256: "d824485d373abf206ff2b87497a25d2bc989870aa46380f3262f8e7af9d795cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.087551, -22.736686, -60.954815, -11.037329]
---

# Fuerza Especial de Lucha Contra la Violencia (FELCV) 2015, Bolivia

Información geoespacial de la Fuerza Especial de Lucha Contra la Violencia (FELCV), que se localizan en el territorio nacional, la FELCV tiene la obligación de recibir tu denuncia en caso de violencia hacia las mujeres ya que es la división especializada de la policía encargada de la prevención, auxilio e investigación, identificación y aprehensión. Esta información fue proporcionada por "Alianza Libres Sin Violencia" que es una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones de la sociedad civil que tienen un trabajo continuo a favor de los derechos de las mujeres bolivianas. Amparada en la Ley N°348 “Ley Integral Garantizar a las Mujeres Una Vida Libre de Violencia”, en la Ley N° 263 “Ley Integral Contra la Trata y Tráfico de Personas” y en otras normativas nacionales vigentes, la Alianza Libres Sin Violencia desde la participación de la sociedad civil activa, vigila el cumplimiento efectivo del derecho de las mujeres a acceder a justicia y a servicios públicos de calidad en casos de violencia hacia las mujeres y trata de personas en Bolivia.

## Ficha técnica

- **Capa original:** `geonode:felcv_2015_04dd8a07`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 95
- **Extensión WGS84:** `[-69.087551, -22.736686, -60.954815, -11.037329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_felcv_2015_04dd8a07`).
[^metadata]: Metadatos de geonode:felcv_2015_04dd8a07 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcv_2015_04dd8a07/datapackage.json`).
