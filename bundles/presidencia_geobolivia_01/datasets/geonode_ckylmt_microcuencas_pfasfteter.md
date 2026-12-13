---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Microcuencas Bolivia"
description: "El mapa muestra las microcuencas que conforman la Cuenca Katari y Lago Menor del Titicaca, esta delimitación fue realizada por el método Pfasfteter, identificando 147 datos. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego dato a fecha noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/metadata.json"
    title: "Metadatos de geonode:ckylmt_microcuencas_pfasfteter en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Microcuencas Bolivia"
    alt_label:
      - "geonode:ckylmt_microcuencas_pfasfteter"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3209042
      sha256: "4a43d3bb1f5fe3931e9d82a72c630093bf896dbbab2c546d38682c55cfbea9d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9123230
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 510442
      sha256: "6bdf9a5ce19ace84e38bad65feae64457102f50fcd07ec14ef983e25e313ca73"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -17.059176, -68.063692, -15.954507]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Microcuencas Bolivia

El mapa muestra las microcuencas que conforman la Cuenca Katari y Lago Menor del Titicaca, esta delimitación fue realizada por el método Pfasfteter, identificando 147 datos. Información proporcionada por el Viceministerio de Recursos Hídricos y Riego dato a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_microcuencas_pfasfteter`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 147
- **Extensión WGS84:** `[-69.231555, -17.059176, -68.063692, -15.954507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_microcuencas_pfasfteter`).
[^metadata]: Metadatos de geonode:ckylmt_microcuencas_pfasfteter en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_microcuencas_pfasfteter/datapackage.json`).
