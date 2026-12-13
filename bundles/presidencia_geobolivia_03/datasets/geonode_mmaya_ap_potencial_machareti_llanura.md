---
type: "Dataset"
title: "Reserva Histórica y de Vida Silvestre \"Héroes del Chaco\" - GAM Macharetí"
description: "Información geográfica de la Reserva Municipal Histórica y de Vida Silvestre, creada mediante la Ley Nº 40/2016 de fecha 25 de octubre de 2016, ubicada en el municipio de Macharetí del departamento de Chuquisaca. Se le otorga al Área Protegida Muncipal la categoría de \"Reserva Histórica y de Vida S…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/metadata.json"
    title: "Metadatos de geonode:mmaya_ap_potencial_machareti_llanura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva Histórica y de Vida Silvestre \"Héroes del Chaco\" - GAM Macharetí"
    alt_label:
      - "geonode:mmaya_ap_potencial_machareti_llanura"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3477
      sha256: "2750b6e7d7c78206b2beb274f188d54ec717cd1d71e28434b28c219a8dd821e5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1895
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22407
      sha256: "af387a0518bbc69ec9b11a27b1fab8294a0024c889cfb84e5a3ac7ae24d60ac1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.693066, -21.003673, -62.191836, -20.462523]
---

# Reserva Histórica y de Vida Silvestre "Héroes del Chaco" - GAM Macharetí

Información geográfica de la Reserva Municipal Histórica y de Vida Silvestre, creada mediante la Ley Nº 40/2016 de fecha 25 de octubre de 2016, ubicada en el municipio de Macharetí del departamento de Chuquisaca. Se le otorga al Área Protegida Muncipal la categoría de "Reserva Histórica y de Vida Silvestre".

## Ficha técnica

- **Capa original:** `geonode:mmaya_ap_potencial_machareti_llanura`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.693066, -21.003673, -62.191836, -20.462523]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_potencial_machareti_llanura`).
[^metadata]: Metadatos de geonode:mmaya_ap_potencial_machareti_llanura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_potencial_machareti_llanura/datapackage.json`).
