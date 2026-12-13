---
type: "Dataset"
title: "Proyectos Cofinanciados por el FONADIN a través del Convenio APS-SA_ Bolivia 2020"
description: "El mapa muestra los proyectos cofinanciados por el Fondo Nacional de Desarrollo Integral (FONADIN) a través del convenio del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA), la información contiene de las gestiones 2016 al 2019. El APS-SA “Fortalecimiento de la Agricult…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/metadata.json"
    title: "Metadatos de geonode:proyectos_fonadin_2020_aps en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Cofinanciados por el FONADIN a través del Convenio APS-SA_ Bolivia 2020"
    alt_label:
      - "geonode:proyectos_fonadin_2020_aps"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28119
      sha256: "7375bcbcf0f6a287e0ed5a836dae20ee673c0c014099a715b8904d4afec670c4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 195310
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39721
      sha256: "e0d2671cd974942751d3ba8db6b9345a3fc413252895d21b6368fa8083a2483f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.11462, -18.860643, -64.874411, -16.594982]
---

# Proyectos Cofinanciados por el FONADIN a través del Convenio APS-SA_ Bolivia 2020

El mapa muestra los proyectos cofinanciados por el Fondo Nacional de Desarrollo Integral (FONADIN) a través del convenio del programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA), la información contiene de las gestiones 2016 al 2019. El APS-SA “Fortalecimiento de la Agricultura Familiar y Soberanía Alimentaria en Zonas de Emigración Hacia Áreas de Producción de Coca en Bolivia” tiene por objetivo general el de: “Contribuir a la reducción de la pobreza (ODM 1a) y la inseguridad alimentaria (ODM 1c) en los municipios definidos como expulsores de mano de obra, apuntando a disminuir los flujos de migración hacia los municipios productores de coca”. Clasificación de los proyectos están en: Infraestructura y Productivo. Los tipos: Apícola, Apoyo a la producción de tarwi y trigo, Fortalecimiento Municipal Mancomunidad, Fortalecimiento Productivo, Ganadería, Hortalizas, Industrialización, Ovino, Piscícola, Puentes, Riego microriego, Vivero, frutales. Información obtenida del FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `geonode:proyectos_fonadin_2020_aps`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 227
- **Extensión WGS84:** `[-67.11462, -18.860643, -64.874411, -16.594982]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_aps`).
[^metadata]: Metadatos de geonode:proyectos_fonadin_2020_aps en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_aps/datapackage.json`).
