---
type: "Dataset"
title: "Tierras Comunitarias de Origen (TCO) Tituladas por el Instituto Nacional de Reforma Agraria - INRA 2012"
description: "Información gráfica del mosaico de predios titulados bajo la modalidad SAN-TCO en áreas comprendidas como Tierras Comunitarias de Origen (TCOS´s), donde se respetan los derechos legalmente adquiridos por terceros, mismos que cuentan con titulo ejecutorial emitido por el Instituto Nacional de Reform…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/metadata.json"
    title: "Metadatos de geonode:tco_titulado_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tierras Comunitarias de Origen (TCO) Tituladas por el Instituto Nacional de Reforma Agraria - INRA 2012"
    alt_label:
      - "geonode:tco_titulado_2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40674976
      sha256: "305957d266d3340dca2c2e39f574c9a5c101de43922d5b47f9a96f791b8d34a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87549822
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2502269
      sha256: "56b28ed3d7d5d813546e9ee8df4b43eb8227a65ae036e18c1462b519e134394f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.494027, -22.905584, -57.713896, -10.900933]
---

# Tierras Comunitarias de Origen (TCO) Tituladas por el Instituto Nacional de Reforma Agraria - INRA 2012

Información gráfica del mosaico de predios titulados bajo la modalidad SAN-TCO en áreas comprendidas como Tierras Comunitarias de Origen (TCOS´s), donde se respetan los derechos legalmente adquiridos por terceros, mismos que cuentan con titulo ejecutorial emitido por el Instituto Nacional de Reforma Agraria en el proceso de saneamiento de la propiedad agraria en Bolivia. El saneamiento de tierras en Bolivia es el procedimiento técnico-jurídico transitorio destinado a regularizar y perfeccionar el derecho de la propiedad agraria y se ejecuta de oficio o a pedido de parte. Datos actualizados a diciembre de 2012 por el Instituto Nacional de Reforma Agraria (INRA) en áreas donde viven los pueblos indígenas originarios, con la activa participación de sus comunidades.

## Ficha técnica

- **Capa original:** `geonode:tco_titulado_2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3440
- **Extensión WGS84:** `[-69.494027, -22.905584, -57.713896, -10.900933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tco_titulado_2012`).
[^metadata]: Metadatos de geonode:tco_titulado_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tco_titulado_2012/datapackage.json`).
