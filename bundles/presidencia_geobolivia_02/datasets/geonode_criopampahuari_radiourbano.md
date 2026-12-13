---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Radio Urbano de la Ciudad de Potosí_ Bolivia"
description: "El mapa muestra la delimitación del radio urbano de la ciudad de potosí de forma referencial. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/metadata.json"
    title: "Metadatos de geonode:criopampahuari_radiourbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Radio Urbano de la Ciudad de Potosí_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_radiourbano"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9414
      sha256: "5f689fe3ef79c829f556ccdb6b56482d2795001622e03908688704e08eb53df1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14055
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20362
      sha256: "d8030a561c8d0dfccd2b0ad7eec8a740bc1098bae7b6408e599e062220dbbc3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.793505, -19.626874, -65.727953, -19.549042]
---

# Plan Director Cuenca Río Pampa Huari – Radio Urbano de la Ciudad de Potosí_ Bolivia

El mapa muestra la delimitación del radio urbano de la ciudad de potosí de forma referencial. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_radiourbano`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.793505, -19.626874, -65.727953, -19.549042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_radiourbano`).
[^metadata]: Metadatos de geonode:criopampahuari_radiourbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_radiourbano/datapackage.json`).
