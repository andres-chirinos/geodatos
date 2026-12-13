---
type: "Dataset"
title: "Valle de las Animas - GAM La Paz"
description: "Información geográfica del Valle de las Animas- GAM La Paz, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/metadata.json"
    title: "Metadatos de geonode:mmaya_valleanimas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Valle de las Animas - GAM La Paz"
    alt_label:
      - "geonode:mmaya_valleanimas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5480
      sha256: "ca9bdd27a16736701aed7d78ee322b3097424eb0b63596da4009a385db74429e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3996
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20322
      sha256: "d7ecd3ab905ec08db42cc164f7aedb2936e18b05a5fd1f733fb0dc8c23d60033"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.043798, -16.554099, -67.987941, -16.484402]
---

# Valle de las Animas - GAM La Paz

Información geográfica del Valle de las Animas- GAM La Paz, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_valleanimas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.043798, -16.554099, -67.987941, -16.484402]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_valleanimas`).
[^metadata]: Metadatos de geonode:mmaya_valleanimas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_valleanimas/datapackage.json`).
