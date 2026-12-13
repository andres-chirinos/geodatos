---
type: "Dataset"
title: "Sistemas Gas Oil, Bolivia 2014"
description: "El mapa muestra la localización de los sistemas eléctricos Aislados basados en generadores Gas Oil, con asignación Diésel, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con información de Nombre del Operador, Localidad, Litros de Asignación de Diésel , Potencia Instalada…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/metadata.json"
    title: "Metadatos de geonode:sistemas_gas_oil_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas Gas Oil, Bolivia 2014"
    alt_label:
      - "geonode:sistemas_gas_oil_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3554
      sha256: "ee829b6e319ea9bfc0fd7242d6cfd049b158847c1f8c933e7641f84851a28ca0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4435
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21021
      sha256: "79d6ab0cbdda472656818301b89d7e1c33140f7cbf5c4b27bca773e21df472d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -16.613213, -60.967183, -10.537381]
---

# Sistemas Gas Oil, Bolivia 2014

El mapa muestra la localización de los sistemas eléctricos Aislados basados en generadores Gas Oil, con asignación Diésel, elaborado por el Viceministerio de Electricidad y Energías Alternativas, con información de Nombre del Operador, Localidad, Litros de Asignación de Diésel , Potencia Instalada y Número de Usuarios Residenciales, para el 2014.

## Ficha técnica

- **Capa original:** `geonode:sistemas_gas_oil_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.762551, -16.613213, -60.967183, -10.537381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_gas_oil_2014`).
[^metadata]: Metadatos de geonode:sistemas_gas_oil_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_gas_oil_2014/datapackage.json`).
