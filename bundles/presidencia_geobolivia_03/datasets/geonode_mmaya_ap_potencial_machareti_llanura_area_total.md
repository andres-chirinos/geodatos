---
type: "Dataset"
title: "Área total de la Reserva Municipal Histórica y de Vida Silvestre Héroes del Chaco - GAM Macharatí"
description: "Información geográfica del Área Protegida Municipal de la Reserva Municipal Histórica y de Vida Silvestre Héroes del Chaco y su área de influencia, creada mediante la Ley Nº 40/2016 de fecha 25 de octubre de 2016, ubicada en el municipio de Macharetí del departamento de Chuquisaca. Se le otorga al…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/metadata.json"
    title: "Metadatos de geonode:mmaya_ap_potencial_machareti_llanura_area_total en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área total de la Reserva Municipal Histórica y de Vida Silvestre Héroes del Chaco - GAM Macharatí"
    alt_label:
      - "geonode:mmaya_ap_potencial_machareti_llanura_area_total"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3867
      sha256: "eb2fd4ac322dfde3cfeef4e0f93f22871f5b43816aed22b255465715e233ce1c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2982
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20198
      sha256: "bacb481c576517af008b8e40e7540fd1cd4a176476068a0e9cddcb94afa3d5d6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.830496, -21.003673, -62.191836, -20.462435]
---

# Área total de la Reserva Municipal Histórica y de Vida Silvestre Héroes del Chaco - GAM Macharatí

Información geográfica del Área Protegida Municipal de la Reserva Municipal Histórica y de Vida Silvestre Héroes del Chaco y su área de influencia, creada mediante la Ley Nº 40/2016 de fecha 25 de octubre de 2016, ubicada en el municipio de Macharetí del departamento de Chuquisaca. Se le otorga al Área Protegida Muncipal la categoría de "Reserva Histórica y de Vida Silvestre".

## Ficha técnica

- **Capa original:** `geonode:mmaya_ap_potencial_machareti_llanura_area_total`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.830496, -21.003673, -62.191836, -20.462435]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura_area_total`).
[^metadata]: Metadatos de geonode:mmaya_ap_potencial_machareti_llanura_area_total en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura_area_total/datapackage.json`).
