---
type: "Dataset"
title: "Provincias y Municipios del Departamento de Potosí_ Bolivia"
description: "El mapa muestra el departamento de Potosí que se creó por Decreto Supremo el 23 de enero de 1826, promulgada por el Mariscal Antonio José de Sucre, la capital del departamento es Potosí fundada el 1 de abril de 1545 por los Capitanes Diego de Zenteno, Juan de Villarroel, Pedro de Cotamiento y Luis…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/metadata.json"
    title: "Metadatos de geonode:provincia_potosi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Provincias y Municipios del Departamento de Potosí_ Bolivia"
    alt_label:
      - "geonode:provincia_potosi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1340508
      sha256: "9c65adcf7a2113ea84a75f42ba2ed161a674ae3555d7792da947bc80043097e1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3117518
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 168646
      sha256: "a13c86550a8763677a2da05500daa337cc56f7ce71fad3f20e41120d821b5cb5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.773873, -22.906568, -64.714387, -17.807111]
---

# Provincias y Municipios del Departamento de Potosí_ Bolivia

El mapa muestra el departamento de Potosí que se creó por Decreto Supremo el 23 de enero de 1826, promulgada por el Mariscal Antonio José de Sucre, la capital del departamento es Potosí fundada el 1 de abril de 1545 por los Capitanes Diego de Zenteno, Juan de Villarroel, Pedro de Cotamiento y Luis Santandia, con el nombre de Villa Imperial de Carlos V. Limita al norte, con los departamentos de Oruro y Cochabamba; al sur, con la república Argentina; al este con los departamentos de Chuquisaca y Tarija y al oeste con la República de Chile, administrativamente el departamento de Potosí se encuentra conformado por 16 provincias, que a la vez, estos se encuentran divididos en 40 municipios. Tiene una superficie aproximada 118.218 Km2, con 823.517 habitantes, densidad poblacional 7.7 hab/km2 (Censo 2012), la minería constituye la principal actividad económica departamental. Las provincias son: Alonso de Ibáñez, Antonio Quijarro, General Bilbao, Charcas, Chayanta, Cornelio Saavedra, Daniel Campos, Enrique Baldivieso, José María Linares, Modesto Omiste, Nor Chichas, Nor Lípez, Rafael Bustillos, Sur Chicas, Sur Lípez y Tomás Frías. Dato del Ministerio de Autonomías del año 2015. Los límites políticos administrativos solo son de carácter referencial y principalmente es solo de visualización de dato.

## Ficha técnica

- **Capa original:** `geonode:provincia_potosi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-68.773873, -22.906568, -64.714387, -17.807111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia_potosi`).
[^metadata]: Metadatos de geonode:provincia_potosi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia_potosi/datapackage.json`).
